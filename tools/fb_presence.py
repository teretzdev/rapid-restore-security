#!/usr/bin/env python3
"""Find the Facebook page of each scanned business and record what it shows.

For every site in tracker/site-scan-all.csv:
  1. fetch the home page and take the first real facebook.com link
  2. open that page and record the public title, description and any notice
Writes tracker/fb-presence.csv.

Facebook shows a login wall to robots on many pages. The script records that
plainly as "login wall" instead of guessing.
"""

import csv
import re
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

TIMEOUT = 20
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122 Safari/537.36"
SKIP = ("sharer", "plugins", "tr?", "login", "help", "policies", "dialog", "share.php", "hashtag", "events/", "photo", "video", "watch", "story")

NOTICES = [
    "this content isn't available", "content isn't available right now",
    "the link you followed may be broken", "page not found",
    "this page isn't available", "permanently closed", "temporarily closed",
]


def get(url):
    out = {"status": None, "final": url, "body": "", "error": ""}
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=ctx) as r:
            out["status"] = r.status
            out["final"] = r.geturl()
            out["body"] = r.read(500000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        out["status"] = e.code
        out["final"] = e.geturl()
        try:
            out["body"] = e.read(200000).decode("utf-8", "replace")
        except Exception:
            pass
    except Exception as e:
        out["error"] = type(e).__name__ + ": " + str(e)[:80]
    return out


def find_page(html, base):
    links = re.findall(r'https?://(?:www\.|m\.|web\.)?facebook\.com/[A-Za-z0-9_.\-/%]+', html, re.I)
    for link in links:
        low = link.lower()
        if any(s in low for s in SKIP):
            continue
        if re.search(r"facebook\.com/(profile\.php\?id=\d+|[A-Za-z0-9_.\-]+)/?", low):
            return link.split("?")[0].rstrip("/")
    return ""


def meta(html, prop):
    m = re.search(r'<meta[^>]+(?:property|name)="%s"[^>]+content="([^"]*)"' % prop, html, re.I)
    if m:
        return re.sub(r"\s+", " ", m.group(1)).strip()
    m = re.search(r'<meta[^>]+content="([^"]*)"[^>]+(?:property|name)="%s"' % prop, html, re.I)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else ""


def check(biz):
    name, home = biz
    row = {"Name": name, "Website": home, "Facebook page": "", "Page status": "", "Title": "", "What the page shows": "", "Flag": ""}
    site = get(home)
    if site["error"]:
        row["Page status"] = "site did not answer"
        return row
    page = find_page(site["body"], site["final"])
    if not page:
        row["Page status"] = "no Facebook link on the site"
        row["Flag"] = "none found"
        return row
    row["Facebook page"] = page
    fb = get(page)
    if fb["error"]:
        row["Page status"] = "page did not answer: " + fb["error"][:40]
        return row
    row["Page status"] = str(fb["status"])
    title = meta(fb["body"], "og:title")
    desc = meta(fb["body"], "og:description")
    row["Title"] = title[:90]
    text = (title + " " + desc).strip()
    row["What the page shows"] = text[:200]
    low = (fb["body"] or "").lower()
    if "login" in fb["final"] or "log in" in text.lower() and not desc:
        row["Flag"] = "login wall"
    for n in NOTICES:
        if n in low or n in text.lower():
            row["Flag"] = n
    if re.search(r"(\d[\d,\.]*)\s*(likes|followers|people like)", text, re.I):
        row["Flag"] = (row["Flag"] + "; " if row["Flag"] else "") + "public counts shown"
    return row


def main():
    rows = list(csv.DictReader(open("tracker/site-scan-all.csv", newline="")))
    jobs = [(r["Name"], r["Website"]) for r in rows if r["Website"].startswith("http")]
    out = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        for i, row in enumerate(ex.map(check, jobs), 1):
            out.append(row)
            print("%3d %-45s %s | %s" % (i, row["Name"][:45], row["Page status"], row["Flag"]))
            sys.stdout.flush()
    with open("tracker/fb-presence.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    found = sum(1 for r in out if r["Facebook page"])
    print("\n%d sites, %d Facebook pages found, wrote tracker/fb-presence.csv" % (len(out), found))


if __name__ == "__main__":
    main()
