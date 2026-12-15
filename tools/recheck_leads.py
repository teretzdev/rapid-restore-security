#!/usr/bin/env python3
"""Recheck a list of leads: real fault, and contact details.

Usage: python3 tools/recheck_leads.py tracker/recheck-targets.csv tracker/recheck-raw.csv

The hand-checked result of the Dec 15 run is in tracker/recheck-results.csv.

For each site: tries https and http, checks the certificate, reads the home
page and up to 6 contact, booking, portal and quote pages. Records forms,
form action address, fields asked for, dead or moved pages, and the email,
phone and street address printed on the site.

No packages: standard library only, like tools/scan_sites.py.
"""

import csv
import gzip
import re
import socket
import zlib
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlparse

TIMEOUT = 15
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TEL = re.compile(r"tel:([+0-9().\- ]{7,20})", re.I)
ADDRESS = re.compile(
    r"\d{2,6}\s+[A-Za-z0-9.'\- ]{2,40}?\b(?:St|Street|Rd|Road|Dr|Drive|Ave|Avenue|Blvd|Boulevard|Pkwy|Parkway|Ln|Lane|Ct|Court|Way|Pl|Place|Hwy|Highway|Cir|Circle|Ste|Suite)\b[^<>\n]{2,40}?(?:MO|Missouri)\s*\d{5}",
    re.I,
)
SKIP_EMAIL = ("sentry", "wixpress", "example.com", "@2x", "schema.org", "domain.com", "sentry.io",
              ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".css", ".js", "godaddy", "squarespace.com",
              "wix.com", "wordpress", "cloudflare", "noreply", "no-reply", "donotreply")
PARK_WORDS = ("this domain is for sale", "buy this domain", "domain for sale", "domain is parked",
              "hugedomains", "sedoparking", "afternic", "is available for purchase")
BAD_TEXTS = ("error establishing a database connection", "account suspended", "site temporarily unavailable",
             "index of /", "not found", "404", "there has been a critical error", "something went wrong",
             "service unavailable", "bad gateway")
WANT = {
    "contact": ("contact", "about", "location", "hours", "team", "staff"),
    "booking": ("appoint", "book", "schedul", "new-patient", "newpatient", "patient-forms", "forms", "request"),
    "portal": ("portal", "pay", "billing", "patient-portal", "patientportal", "mychart", "login", "sign-in", "signin"),
    "quote": ("quote", "estimate", "intake", "consult", "finance", "apply", "claim"),
}
SKIP_HOSTS = ("facebook", "instagram", "twitter", "x.com", "linkedin", "youtube", "google", "goo.gl",
              "yelp", "tiktok", "pinterest", "waze", "apple.com", "bing", "yahoo", "godaddy", "squarespace.com",
              "wixsite", "realtor.com", "zillow", "trulia", "homes.com", "caredash", "healthgrades")
SKIP_FILE = (".pdf", ".jpg", ".png", ".svg", ".webp", ".gif", ".mp4", ".zip", ".doc", ".docx", ".xlsx")


def clean(t):
    return re.sub(r"\s+", " ", t or "").strip()


def fetch(url):
    out = {"url": url, "status": None, "final": url, "body": "", "error": "", "cert": ""}
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*", "Accept-Encoding": "gzip"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as r:
            out["status"] = r.status
            out["final"] = r.geturl()
            raw = r.read(800000)
            if r.headers.get("Content-Encoding", "") == "gzip":
                raw = gzip.decompress(raw)
            elif r.headers.get("Content-Encoding", "") == "deflate":
                raw = zlib.decompress(raw)
            enc = r.headers.get_content_charset() or "utf-8"
            out["body"] = raw.decode(enc, "replace")
    except urllib.error.HTTPError as e:
        out["status"] = e.code
        out["final"] = e.geturl()
        try:
            out["body"] = e.read(300000).decode("utf-8", "replace")
        except Exception:
            pass
    except ssl.SSLCertVerificationError as e:
        out["cert"] = "rejected: " + (getattr(e, "verify_message", "") or str(e))[:90]
    except ssl.SSLError as e:
        out["cert"] = "rejected: " + str(e)[:90]
    except urllib.error.URLError as e:
        reason = getattr(e, "reason", e)
        if isinstance(reason, ssl.SSLCertVerificationError):
            out["cert"] = "rejected: " + (getattr(reason, "verify_message", "") or str(reason))[:90]
        elif isinstance(reason, ssl.SSLError):
            out["cert"] = "rejected: " + str(reason)[:90]
        elif isinstance(reason, socket.timeout):
            out["error"] = "timeout"
        else:
            out["error"] = str(reason)[:100]
    except Exception as e:  # timeout, reset
        out["error"] = type(e).__name__ + ": " + str(e)[:80]
    return out


def page_text(body):
    body = re.sub(r"(?is)<(script|style|noscript).*?</\1>", " ", body)
    return clean(re.sub(r"(?s)<[^>]+>", " ", body)).lower()


def links(base, body):
    out = {}
    for href in re.findall(r'href=["\']([^"\']+)["\']', body, re.I):
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        low = href.lower()
        if any(x in low for x in SKIP_FILE) or any(h in low for h in SKIP_HOSTS):
            continue
        full = urljoin(base, href).split("#")[0]
        if urlparse(full).netloc.lower().replace("www.", "") != urlparse(base).netloc.lower().replace("www.", ""):
            continue
        out.setdefault(full, low)
    return out


def pick(all_links, limit_per=2, total=7):
    picked, seen = [], set()
    for kind, words in WANT.items():
        n = 0
        for url, _ in all_links.items():
            leaf = urlparse(url).path.rstrip("/").split("/")[-1].lower() if urlparse(url).path.strip("/") else ""
            if leaf in seen:
                continue
            if any(w in leaf for w in words):
                picked.append((kind, url))
                seen.add(leaf)
                n += 1
                if n >= limit_per:
                    break
    # contact comes last: drop it first if over the limit
    picked = [p for p in picked if p[0] != "contact"] + [p for p in picked if p[0] == "contact"]
    return picked[:total]


def forms_of(html):
    out = []
    for m in re.finditer(r"(?is)<form\b[^>]*>", html):
        tag = m.group(0)
        act = re.search(r'action=["\']([^"\']*)["\']', tag, re.I)
        meth = re.search(r'method=["\']([^"\']*)["\']', tag, re.I)
        out.append(((act.group(1) if act else "(none)"), (meth.group(1) if meth else "get").lower()))
    types = re.findall(r'(?i)<input\b[^>]*type=["\']([^"\']+)', html)
    names = re.findall(r'(?i)<input\b[^>]*name=["\']([^"\']+)', html)
    areas = re.findall(r'(?i)<textarea\b[^>]*name=["\']([^"\']+)', html)
    return out, types, names, areas


def check_site(row):
    name, site = row["Name"].strip(), row["Website"].strip()
    host = urlparse(site if "://" in site else "https://" + site).netloc
    r = {"Name": name, "Website": "", "Home status": "", "Https": "", "Cert": "", "Pages checked": "",
         "Forms": "", "Form action": "", "Fields asked": "", "Flags": "", "What the site shows": "",
         "Email": "", "Phone on page": "", "Address": "", "Note": ""}

    https = fetch("https://" + host + "/")
    http_r = fetch("http://" + host + "/")
    if https["status"] and https["status"] < 400:
        base, home = "https://" + host + "/", https
        r["Https"] = "ok " + str(https["status"])
        r["Website"] = home["final"]
        if http_r["status"] and http_r["final"].startswith("https://"):
            r["Https"] += "; http redirects to https"
        elif http_r["status"]:
            r["Https"] += "; http also serves the site, no redirect"
        elif http_r["error"]:
            r["Https"] += "; http refuses: " + http_r["error"][:40]
    elif https["cert"]:
        r["Cert"] = https["cert"]
        if http_r["status"] and http_r["status"] < 400:
            base, home = "http://" + host + "/", http_r
            r["Website"] = http_r["final"]
            r["Https"] = "no usable https"
        else:
            r["Home status"] = "https cert rejected; http " + (str(http_r["status"] or http_r["error"]))
            return r
    elif http_r["status"] and http_r["status"] < 400:
        base, home = "http://" + host + "/", http_r
        r["Website"] = http_r["final"]
        r["Https"] = "https " + (str(https["status"]) if https["status"] else https["error"][:50]) + "; no redirect to https"
        r["Cert"] = https["cert"]
    else:
        r["Home status"] = "no answer: https " + (str(https["status"] or https["error"])[:40]) + "; http " + (str(http_r["status"] or http_r["error"])[:40])
        r["Website"] = site
        return r

    if home["status"] >= 400:
        r["Home status"] = str(home["status"])
    else:
        r["Home status"] = str(home["status"]) + (" -> " + home["final"] if home["final"] != base else "")

    html = home["body"]
    low = html.lower()
    txt = page_text(html)
    flags, seen_txt = [], []

    if "just a moment" in low[:6000] or "performing security verification" in low[:6000] or "cf-challenge" in low:
        flags.append("robot wall")

    # home page forms and fields
    home_forms, home_types, home_names, home_areas = forms_of(html)
    emails = [e.lower() for e in EMAIL.findall(html)]
    phones = [clean(t) for t in TEL.findall(html)]
    addrs = [clean(a) for a in ADDRESS.findall(html)]
    emails = [e for e in dict.fromkeys(emails) if not any(x in e for x in SKIP_EMAIL)]

    # contact pages and the rest
    all_links = links(base, html)
    picked = pick(all_links)
    checked, pages_read = [], []
    page_forms = list(home_forms)
    page_types = list(home_types)
    page_names = list(home_names)
    page_areas = list(home_areas)
    for kind, url in picked:
        pr = fetch(url)
        st = str(pr["status"] or pr["error"] or "?")
        checked.append(url.replace("https://", "").replace("http://", "") + "=" + st)
        if pr["status"] and pr["status"] < 400 and not pr["error"]:
            pages_read.append(url)
            f, types, names, areas = forms_of(pr["body"])
            page_forms += f
            page_types += types
            page_names += names
            page_areas += areas
            ptxt = page_text(pr["body"])
            for bad in BAD_TEXTS:
                if bad in ptxt and bad not in seen_txt and len(ptxt) < 4000:
                    seen_txt.append(bad)
            emails += [e.lower() for e in EMAIL.findall(pr["body"])]
            phones += [clean(t) for t in TEL.findall(pr["body"])]
            addrs += [clean(a) for a in ADDRESS.findall(pr["body"])]
            if pr["final"] != url and urlparse(pr["final"]).netloc.lower().replace("www.", "") != urlparse(base).netloc.lower().replace("www.", ""):
                r["Note"] = (r["Note"] + " " + url.replace("https://", "").replace("http://", "") + " sends visitors to " + urlparse(pr["final"]).netloc + ".").strip()
        elif pr["status"] in (403, 429):
            flags.append("robot blocked %s (%s)" % (url.replace("https://", "").replace("http://", ""), pr["status"]))
        elif pr["status"] and pr["status"] >= 400:
            flags.append("dead page %s (%s)" % (url.replace("https://", "").replace("http://", ""), pr["status"]))

    emails = [e for e in dict.fromkeys(emails) if not any(x in e for x in SKIP_EMAIL)]
    phones = list(dict.fromkeys(phones))
    addrs = list(dict.fromkeys(addrs))

    # form facts
    if page_forms:
        schemes = []
        for act, meth in page_forms:
            if act.startswith("http://"):
                schemes.append("http")
            elif act.startswith("https://"):
                schemes.append("https")
            else:
                schemes.append("same page")
        r["Forms"] = str(len(page_forms))
        r["Form action"] = "; ".join(dict.fromkeys(a for a, _ in page_forms))[:160]
        if "http" in schemes and base.startswith("https://"):
            flags.append("form posts over plain http")
        inputs = [t for t in page_types if t.lower() not in ("hidden", "submit", "button", "reset")]
        if inputs:
            r["Fields asked"] = ", ".join(dict.fromkeys(x.lower() for x in inputs))
        if page_types and any(t.lower() == "password" for t in page_types):
            r["Fields asked"] += " (password field)"
        if base.startswith("http://") and (any(t.lower() in ("email", "tel", "text", "password") for t in page_types) or page_areas):
            flags.append("plain http page with a form that asks for details")
    else:
        r["Forms"] = "0"

    if base.startswith("http://"):
        flags.append("no padlock: site runs on http")
    if any(w in txt for w in PARK_WORDS):
        flags.append("parking page text")
    if "coming soon" in txt and "under construction" in txt:
        flags.append("coming soon text")
    for bad in ("something went wrong", "error establishing a database connection", "account suspended", "there has been a critical error"):
        if bad in txt:
            flags.append("page text: " + bad)
    mixed = re.findall(r'(?:src|action)=["\']http://[^"\']+', html.lower())
    if base.startswith("https://") and mixed:
        flags.append("page loads %d item(s) over http" % len(mixed))

    r["Pages checked"] = "; ".join(checked)
    r["Flags"] = "; ".join(dict.fromkeys(flags)) or "no fault found"
    r["Email"] = " / ".join(emails[:3])
    r["Phone on page"] = " / ".join(phones[:3])
    r["Address"] = " / ".join(addrs[:2])[:160]
    short = []
    if page_forms or page_areas:
        short.append("%d form(s) on the site" % len(page_forms) if page_forms else "form fields present")
        if page_names or page_areas:
            short.append("asks: " + ", ".join(dict.fromkeys([n for n in page_names if n.lower() not in ("submit", "form_id", "gform_submit", "gform_target_page_number_1", "gform_source_page_number_1", "_wpnonce", "_wp_http_referer", "gform_field_values", "gform_ajax", "gform_unique_id", "state_1", "gform_submit_button_1")][:8] + page_areas[:3]))[:120])
    if seen_txt:
        short.append("text seen: " + ", ".join(seen_txt))
    r["What the site shows"] = "; ".join(short)[:240]
    return r


def main(src, out):
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    with ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(check_site, rows))
    fields = ["Name", "Website", "Home status", "Https", "Cert", "Pages checked", "Forms", "Form action",
              "Fields asked", "Flags", "What the site shows", "Email", "Phone on page", "Address", "Note"]
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(results)
    for r in results:
        print("%-34s %-14s %-12s %s" % (r["Name"][:34], r["Home status"][:14], r["Flags"][:12] or "-", r["Flags"][:110]))
        print("    email: %s | phone: %s | addr: %s" % (r["Email"][:50], r["Phone on page"][:25], r["Address"][:60]))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
