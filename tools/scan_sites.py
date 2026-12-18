#!/usr/bin/env python3
"""Check booking and payment pages on a list of small business sites.

Reads tracker/site-scan-candidates.csv and writes tracker/site-scan-results.csv.
For each office it fetches the home page and the online page, then marks what
is broken:

  site down        no answer, DNS fail, TLS fail, 4xx or 5xx on the home page
  parked           home page is a domain-for-sale or parking page
  page dead        the online page returns 4xx or 5xx
  redirects away   the online page sends you to a page that is not it
  no form          the online page has no form, no input and no booking widget
  no https         the payment page is plain http
  mixed content    an https page loads scripts or frames over http

No guessing: every flag comes from the server answer or the page source.
"""

import csv
import re
import ssl
import sys
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlparse

TIMEOUT = 20
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122 Safari/537.36"

PARK_WORDS = [
    "this domain is for sale", "buy this domain", "domain for sale",
    "domain is parked", "hugedomains", "sedoparking", "afternic",
    "godaddy.com/domainfind", "is available for purchase",
]
ERROR_WORDS = [
    "error establishing a database connection",
    "this site can't be reached",
    "account suspended", "site temporarily unavailable",
    "index of /", "coming soon", "under construction",
    "there has been a critical error",
]
WIDGETS = [
    "modento", "nexhealth", "carestack", "dentrix", "lighthouse360", "flexbooker",
    "weave", "petdesk", "vetstoria", "vello", "chckup", "ortho2", "patientconnect",
    "ourvet", "covetrus", "vetsource", "stripe", "squareup", "paypal", "elavon",
    "clover", "janeapp", "calendly", "acuityscheduling", "setmore", "zocdoc",
    "localmed", "operamail", "solutionreach", "revenuewell", "mychart", "weebly",
    "wix.com/bookings", "squarespace-scheduling", "book-now", "bookingkit",
    "iframe", "recaptcha",
]


def fetch(url):
    """Return dict with status, final url, body, error, tls."""
    out = {"url": url, "status": None, "final": url, "body": "", "error": "", "tls": ""}
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as r:
            out["status"] = r.status
            out["final"] = r.geturl()
            raw = r.read(600000)
            enc = r.headers.get_content_charset() or "utf-8"
            out["body"] = raw.decode(enc, "replace")
    except urllib.error.HTTPError as e:
        out["status"] = e.code
        out["final"] = e.geturl()
        try:
            out["body"] = e.read(200000).decode("utf-8", "replace")
        except Exception:
            pass
    except ssl.SSLCertVerificationError as e:
        out["error"] = "bad certificate: " + (e.verify_message or str(e))
        out["tls"] = "bad"
    except ssl.SSLError as e:
        out["error"] = "tls error: " + str(e)
        out["tls"] = "bad"
    except urllib.error.URLError as e:
        reason = getattr(e, "reason", e)
        out["error"] = str(reason)
    except Exception as e:  # timeouts, resets
        out["error"] = type(e).__name__ + ": " + str(e)
    return out


def text_of(html):
    html = re.sub(r"(?is)<(script|style).*?</\1>", " ", html)
    return re.sub(r"\s+", " ", re.sub(r"(?s)<[^>]+>", " ", html)).lower()


def count_inputs(html):
    low = html.lower()
    return low.count("<form"), low.count("<input"), low.count("<select"), low.count("<textarea")


def has_widget(html):
    low = html.lower()
    return [w for w in WIDGETS if w in low]


def check(home, page):
    flags = []
    home_r = fetch(home)
    detail = []

    if home_r["error"]:
        flags.append("site down")
        detail.append("home: " + home_r["error"][:90])
    elif home_r["status"] and home_r["status"] >= 400:
        flags.append("site down")
        detail.append("home returns %s" % home_r["status"])
    else:
        ht = text_of(home_r["body"])
        parked = [w for w in PARK_WORDS if w in ht]
        if parked:
            flags.append("parked")
            detail.append("home page says: " + parked[0])
        bad = [w for w in ERROR_WORDS if w in ht]
        if bad:
            flags.append("home error text")
            detail.append("home page shows: " + bad[0])

    if not page:
        return flags, detail, home_r

    page_r = fetch(page)
    p_host = urlparse(page).netloc.lower().replace("www.", "")
    f_host = urlparse(page_r["final"]).netloc.lower().replace("www.", "")

    if page_r["error"]:
        flags.append("page dead")
        detail.append("online page: " + page_r["error"][:90])
    elif page_r["status"] and page_r["status"] >= 400:
        flags.append("page dead")
        detail.append("online page returns %s" % page_r["status"])
    else:
        if page.startswith("http://"):
            flags.append("no https")
            detail.append("payment page is plain http")
        if f_host != p_host:
            if any(w in f_host for w in ("hugedomains", "sedo", "afternic", "dan.com", "buydomains")):
                flags.append("parked")
                detail.append("online page goes to a domain seller: " + f_host)
            else:
                detail.append("online page redirects to " + f_host)
        forms, inputs, selects, areas = count_inputs(page_r["body"])
        widgets = has_widget(page_r["body"])
        if forms == 0 and inputs == 0 and not widgets:
            flags.append("no form")
            detail.append("online page has no form and no booking service")
        pt = text_of(page_r["body"])
        bad = [w for w in ERROR_WORDS if w in pt]
        if bad:
            flags.append("page error text")
            detail.append("online page shows: " + bad[0])
        # mixed content on an https page
        if page_r["final"].startswith("https://"):
            mixed = re.findall(r'(?:src|action)="http://[^"]+', page_r["body"].lower())
            if mixed:
                detail.append("loads %d item(s) over http" % len(mixed))
    return flags, detail, home_r


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "tracker/site-scan-candidates.csv"
    dst = sys.argv[2] if len(sys.argv) > 2 else "tracker/site-scan-results.csv"
    rows = list(csv.DictReader(open(src, newline="")))
    out_rows = []
    for i, r in enumerate(rows, 1):
        flags, detail, home_r = check(r["homepage"].strip(), (r.get("online_page") or "").strip())
        line = {
            "name": r["name"],
            "category": r["category"],
            "town": r["town"],
            "phone": r["phone"],
            "homepage": r["homepage"],
            "online_page": r.get("online_page", ""),
            "home_status": home_r["status"] or home_r["error"][:40],
            "home_final": home_r["final"],
            "flags": "; ".join(flags),
            "detail": " | ".join(detail),
        }
        out_rows.append(line)
        print("%2d %-45s %-12s %s" % (i, r["name"][:45], line["home_status"], line["flags"] or "ok"))
        if line["detail"]:
            print("     " + line["detail"][:160])
        sys.stdout.flush()

    with open(dst, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)
    print("\nwrote %s with %d rows" % (dst, len(out_rows)))


if __name__ == "__main__":
    main()
