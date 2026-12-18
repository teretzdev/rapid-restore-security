#!/usr/bin/env python3
"""Merge both scans into one table for the spreadsheet.

Reads tracker/site-scan-results.csv (batch 1, already browser-patched) and
tracker/site-scan-results-2.csv (batch 2), applies the verdicts seen in the
browser, and writes tracker/site-scan-all.csv.
"""

import csv

BROKEN = "Broken - confirmed"
HTTP = "No padlock (http only)"
WORKS = "Works"
UNKNOWN = "Could not check"

# Batch 2: what the browser showed. Anything not listed here falls back to the
# server answer: no flags = Works, "no https" = No padlock, the rest = unknown.
b2 = {
 "Scanlon Family Dental": (BROKEN, "Pay page says: Something Went Wrong! Please contact your dental office for assistance.", "browser"),
 "Lincoln County Animal Hospital": (BROKEN, "Covetrus booking page opens an error page: Something went wrong.", "browser"),
 "Imperial Animal Hospital": (BROKEN, "Home page carries 16 injected links to casino, crypto and foreign sites.", "browser"),
 "STL Premier Real Estate": (BROKEN, "The Search link in the menu goes to a 404 page.", "browser"),
 "My St. Peters Dentist": (BROKEN, "Old domain now redirects to Piper Hill Dentistry; the old appointment link is dead.", "browser"),
 "Row & Pucel DDS": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "My Wildwood Dentist": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "Jungermann Dental Care": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "Total Care Dental": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "Jewell Animal Hospital": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "Cottleville Animal Hospital": (WORKS, "Server sends http to https (302). My first flag was wrong.", "script"),
 "The Merle Schneider Group": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "Kirkwood Real Estate": (HTTP, "Self-signed certificate. https shows a browser warning, so the site runs on http only.", "browser"),
 "Gateway Real Estate": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 "Big Bend Realty": (WORKS, "Server sends http to https (301). My first flag was wrong.", "script"),
 # browser-checked and fine
 "Michael F. Grasso DDS": (WORKS, "Loaded in a browser, 403 was bot blocking.", "browser"),
 "Licata Dental": (WORKS, "RevenueWell request form loads with 3 steps.", "browser"),
 "Demko Orthodontics": (WORKS, "Page loads; pay buttons go to lq-pay.net.", "browser"),
 "Carron Family Dental": (WORKS, "PatientsReach booking page loads.", "browser"),
 "St. Louis Dental West": (WORKS, "Loaded in a browser; NexHealth booking loads.", "browser"),
 "Sunset Tower Family & Implant Dentistry": (WORKS, "Loaded in a browser, contact form works.", "browser"),
 "Dardenne Dental Arts": (WORKS, "Loaded in a browser, request page has a form.", "browser"),
 "Cottleville Smiles": (WORKS, "Site moved to Good Company Dental; Modento booking loads.", "browser"),
 "Confident Smiles & Implants": (WORKS, "Modento booking page loads.", "browser"),
 "Parkway Family Dental Care": (WORKS, "Loaded in a browser, contact form works.", "browser"),
 "Derhake Dental": (WORKS, "mydentistlink booking page loads.", "browser"),
 "Lindbergh Dental": (WORKS, "Appointment page loads with 30 fields.", "browser"),
 "Pristine Dental and Orthodontics": (WORKS, "Carestack booking loads.", "browser"),
 "Kersting Veterinary Hospital": (WORKS, "Book now page loads with the booking widget.", "browser"),
 "Yorkshire Animal Hospital": (WORKS, "PetDesk sign-up page loads.", "browser"),
 "Barrett Station Veterinary Clinic": (WORKS, "Chckup booking page loads.", "browser"),
 "Affton Veterinary Clinic": (WORKS, "Online store page loads.", "browser"),
 "Watson Road Veterinary Clinic": (WORKS, "Pharmacy page loads.", "browser"),
 "Pet Pals Animal Hospital": (WORKS, "Booking page loads with 27 fields.", "browser"),
 "Pet Health Center": (WORKS, "DaySmart login page loads.", "browser"),
 "MetroVet St. Louis": (WORKS, "Refill form loads with 55 fields.", "browser"),
 "Wright City and Warrenton Veterinary Clinics": (WORKS, "Loaded in a browser; pharmacy page loads.", "browser"),
 "Rebecca Darland Pet Clinic": (WORKS, "Pharmacy page loads.", "browser"),
 "Jones Animal Health Clinic": (WORKS, "Booking page loads with the widget.", "browser"),
 "Key Cornerstone Realty": (WORKS, "Home loads; the contact page is /contact, so the URLs I was given were stale.", "browser"),
 "Alexander Realty Homes": (WORKS, "Redirects to alexrlty.com, same office as the first scan.", "browser"),
 "Dutchman Realty": (WORKS, "Loaded in a browser, listings page works.", "browser"),
 "Mike Fisher & Associates Realty": (WORKS, "Loaded in a browser, listings page works.", "browser"),
 "First Freedom Properties": (WORKS, "Home page loads with a form.", "browser"),
 "Hilbert Nation Realty": (WORKS, "Google Sites page loads.", "browser"),
 "Koda Realty": (WORKS, "Home and search page load.", "browser"),
 "The Otto Group": (WORKS, "Home page loads.", "browser"),
 "GFW Properties LLC": (WORKS, "Home page loads.", "browser"),
 "Susan Brewer Service First Real Estate": (WORKS, "Contact page loads with 25 fields.", "browser"),
 "Envision Realty": (WORKS, "Contact page loads.", "browser"),
 "Westbound Real Estate": (WORKS, "Homes for sale page loads.", "browser"),
 "Bethany DeMaggio Realtor": (WORKS, "Home page loads with a form.", "browser"),
 "EXIT Elite Realty": (WORKS, "Search page loads.", "browser"),
 "Sunset Realty Co.": (WORKS, "Page loads. The contact page is text only, no form.", "browser"),
 "Heartland Realty": (WORKS, "Search page loads with the IDX frame.", "browser"),
 # checked but no clear answer
 "Plahn DDS": (UNKNOWN, "The domain did not answer from this machine.", "browser"),
 "Fenton Family Dentistry": (UNKNOWN, "The domain did not answer from this machine.", "browser"),
 "Des Peres Family Dentistry": (UNKNOWN, "Cloudflare bot check; open it in your own browser.", "browser"),
 "De Soto Veterinary Hospital": (UNKNOWN, "Connection closed from this machine.", "browser"),
 "Veterinary Care Center": (UNKNOWN, "Cloudflare bot check; open it in your own browser.", "browser"),
 "Clayton Road Veterinary Hospital": (UNKNOWN, "Home loads; the pharmacy page sits behind Cloudflare.", "browser"),
 "Kehrs Mill Veterinary Care": (UNKNOWN, "Home loads; the pharmacy page sits behind Cloudflare.", "browser"),
 "Hillside Animal Hospital": (UNKNOWN, "Home loads; the pharmacy page sits behind Cloudflare.", "browser"),
 "Old Webster Animal Hospital": (UNKNOWN, "Home loads; the pharmacy page came back empty.", "browser"),
 "Back on Track Veterinary Hospital": (UNKNOWN, "PetDesk page loads but shows no form.", "browser"),
 "The Pet Vet": (UNKNOWN, "Cloudflare bot check on the bare domain.", "browser"),
 "Main Key Realty": (UNKNOWN, "Cloudflare bot check on the contact page.", "browser"),
 "Little Pearls Pediatric Dentistry": (UNKNOWN, "Home page returned 403 to a robot; not opened in a browser.", "script"),
}


# Batch 3: Warrenton, Wright City and Wentzville.
b3 = {
 "Animal Talk Medical Center": (BROKEN, "PetDesk page says the clinic is no longer receiving appointment requests through PetDesk.", "browser"),
 "Advanced Dental of Wentzville": (UNKNOWN, "Cloudflare bot check; open it in your own browser.", "browser"),
 "Borello and Rieser Dental": (UNKNOWN, "Cloudflare bot check; open it in your own browser.", "browser"),
 "Gateway Veterinary Hospital": (UNKNOWN, "Cloudflare bot check; open it in your own browser.", "browser"),
 "Accent Dental of Wentzville": (WORKS, "Modento booking page loads with the form.", "browser"),
 "Bear Creek Animal Hospital": (WORKS, "Booking page loads with the booking widget.", "browser"),
 "Mid-Rivers Equine Centre": (WORKS, "Request page loads with 53 fields.", "browser"),
 "My Crossroads Dentist": (WORKS, "Booking form loads. Server sends http to https, so my http flag was wrong.", "browser"),
 "Veterinary Orthopedic Surgery Center": (WORKS, "Home and contact page load with a form. The coming soon text was a false alarm.", "browser"),
 "Warrenton Family Dentistry": (WORKS, "Site loads fast. The Pay Now button is the site builder's checkout button; I did not open the checkout.", "browser"),
 "Wentzville Veterinary Clinic": (WORKS, "Book now page loads with the booking widget.", "browser"),
 "Westplex Real Estate": (WORKS, "Home and valuation pages load. Server sends http to https.", "browser"),
 "John Meier Realty": (WORKS, "Home and listings load. Server sends http to https (308).", "browser"),
}


def batch1(row):
    detail = row.get("detail", "")
    flags = row.get("flags", "")
    if detail.startswith("CONFIRMED"):
        return BROKEN, detail.replace("CONFIRMED: ", ""), "browser"
    if detail.startswith("ok"):
        return WORKS, detail.replace("ok - ", ""), "browser"
    if flags == "could not check":
        return UNKNOWN, detail, "script"
    if not flags:
        return WORKS, "Home and online page answered 200 with a form.", "script"
    if flags == "no https":
        return HTTP, detail or "Page served over http.", "script"
    return UNKNOWN, detail, "script"


def batch2(row):
    name = row["name"]
    if name in b2:
        return b2[name]
    flags = (row.get("flags") or "").strip()
    if not flags:
        return WORKS, "Home and online page answered 200 with a form.", "script"
    if flags == "no https":
        return HTTP, "Page served over plain http.", "script"
    return UNKNOWN, row.get("detail", ""), "script"


rows = []
for row in csv.DictReader(open("tracker/site-scan-results.csv", newline="")):
    v, e, how = batch1(row)
    rows.append(["1", row["name"], row["category"], row["town"], row["phone"], row["homepage"], row["online_page"], v, e, how])
for row in csv.DictReader(open("tracker/site-scan-results-2.csv", newline="")):
    v, e, how = batch2(row)
    rows.append(["2", row["name"], row["category"], row["town"], row["phone"], row["homepage"], row["online_page"], v, e, how])
for row in csv.DictReader(open("tracker/site-scan-results-3.csv", newline="")):
    name = row["name"]
    if name in b3:
        v, e, how = b3[name]
    else:
        v, e, how = WORKS, "Home and online page answered 200 with a form.", "script"
    rows.append(["3", name, row["category"], row["town"], row["phone"], row["homepage"], row["online_page"], v, e, how])

rows.sort(key=lambda r: ({BROKEN: 0, HTTP: 1, UNKNOWN: 2, WORKS: 3}[r[7]], r[1]))
header = ["Batch", "Name", "Kind", "Town", "Phone", "Website", "Booking or payment page", "Verdict", "What I saw", "Checked how"]
with open("tracker/site-scan-all.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(header)
    w.writerows(rows)

counts = {}
for r in rows:
    counts[r[7]] = counts.get(r[7], 0) + 1
print("rows:", len(rows))
for k, v in counts.items():
    print(" %-24s %d" % (k, v))
print("\n=== BROKEN ===")
for r in rows:
    if r[7] == BROKEN:
        print("%s | %s | %s | %s | %s" % (r[1], r[3], r[4], r[5], r[8]))
print("\n=== NO PADLOCK ===")
for r in rows:
    if r[7] == HTTP:
        print("%s | %s | %s | %s" % (r[1], r[3], r[4], r[5]))
