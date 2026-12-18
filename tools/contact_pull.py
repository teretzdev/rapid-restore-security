#!/usr/bin/env python3
"""Pull phone, email and street address from a list of sites.

Usage: python3 tools/contact_pull.py tracker/contact-targets.csv tracker/contact-info.csv
Input columns: Name,Website,Booking or payment page
No packages: only the standard library, like tools/scan_sites.py.
"""

import csv
import re
import ssl
import sys
import urllib.error
import urllib.request
from urllib.parse import urljoin, urlparse

TIMEOUT = 20
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
TEL = re.compile(r"tel:([+0-9().\-\s]{7,20})", re.I)
ADDRESS = re.compile(
    r"\d{2,6}\s+[A-Za-z0-9.'\- ]{2,40}?\b(?:St|Street|Rd|Road|Dr|Drive|Ave|Avenue|Blvd|Boulevard|Pkwy|Parkway|Ln|Lane|Ct|Court|Way|Pl|Place|Hwy|Highway|Cir|Circle)\b[^<>\n]{0,40}?(?:MO|Missouri)\s*\d{5}",
    re.I,
)
SKIP_EMAIL = ("sentry", "wixpress", "example.com", "@2x", "schema.org", "domain.com",
              ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".css", ".js")
CONTACT_WORDS = ("contact", "about", "location", "hours")


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def fetch(url):
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as r:
            raw = r.read(600000)
            enc = r.headers.get_content_charset() or "utf-8"
            return r.status, r.geturl(), raw.decode(enc, "replace"), ""
    except urllib.error.HTTPError as e:
        try:
            body = e.read(200000).decode("utf-8", "replace")
        except Exception:
            body = ""
        return e.code, e.geturl(), body, ""
    except Exception as e:  # noqa: BLE001
        return None, url, "", type(e).__name__ + ": " + str(e)[:80]


def collect(html):
    emails = []
    for e in EMAIL.findall(html):
        e = e.strip(".").lower()
        if any(x in e for x in SKIP_EMAIL):
            continue
        if e not in emails:
            emails.append(e)
    tels = [clean(t) for t in TEL.findall(html)]
    addrs = [clean(re.sub(r"\s+", " ", a)) for a in ADDRESS.findall(html)]
    return emails, tels, addrs


def contact_links(base, html):
    links = []
    for href in re.findall(r'href=["\']([^"\']+)["\']', html):
        low = href.lower()
        if "facebook" in low or low.startswith(("mailto:", "tel:")):
            continue
        if any(w in low for w in CONTACT_WORDS):
            full = urljoin(base, href).split("#")[0]
            if urlparse(full).netloc == urlparse(base).netloc and full not in links:
                links.append(full)
    return links[:3]


def main(src, out):
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    fields = ["Name", "Website", "Booking or payment page", "Pages fetched", "Phone on page",
              "Email", "Street address", "Note"]
    with open(out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        for row in rows:
            name, site, book = row["Name"], row["Website"], row.get("Booking or payment page", "")
            print("== " + name + " " + site, flush=True)
            emails, tels, addrs, pages, note = [], [], [], [], ""
            status, final, body, err = fetch(site)
            if err:
                note = "site did not answer: " + err
            else:
                pages.append(final)
                if status and status >= 400:
                    note = "home returned %s" % status
                for link in contact_links(final, body):
                    s2, f2, b2, e2 = fetch(link)
                    if not e2 and s2 and s2 < 400:
                        pages.append(f2)
                        e, t, a = collect(b2)
                        emails += [x for x in e if x not in emails]
                        tels += [x for x in t if x not in tels]
                        addrs += [x for x in a if x not in addrs]
                e, t, a = collect(body)
                emails += [x for x in e if x not in emails]
                tels += [x for x in t if x not in tels]
                addrs += [x for x in a if x not in addrs]
            if book:
                s3, f3, b3, e3 = fetch(book)
                if not e3:
                    e, t, a = collect(b3)
                    emails += [x for x in e if x not in emails]
                    tels += [x for x in t if x not in tels]
                    addrs += [x for x in a if x not in addrs]
            w.writerow({
                "Name": name, "Website": site, "Booking or payment page": book,
                "Pages fetched": " ; ".join(dict.fromkeys(pages)) or "none",
                "Phone on page": " / ".join(tels[:3]),
                "Email": " / ".join(emails[:4]),
                "Street address": " / ".join(dict.fromkeys(addrs))[:200],
                "Note": note,
            })
            print("  phone:", tels[:3])
            print("  email:", emails[:4])
            print("  address:", addrs[:3], flush=True)
    print("wrote " + out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
