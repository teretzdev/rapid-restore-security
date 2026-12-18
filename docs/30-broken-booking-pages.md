Broken booking and payment pages: scan of 44 St. Louis area offices

Run on Dec 13, 2026. List: tracker/site-scan-candidates.csv. Raw result: tracker/site-scan-results.csv.
Method: tools/scan_sites.py fetches the home page and the online page. Every 403 was then opened again in a real browser, because a 403 is often bot blocking, not a broken page.

What was checked

| Kind | Offices |
| --- | --- |
| Dental and orthodontic | 15 |
| Veterinary | 15 |
| Real estate | 14 |

Confirmed problems (4)

1. St. Charles Animal Hospital, St. Charles, (636) 723-2400.
   The PetDesk booking page is still live but says: "no longer receiving appointment requests through PetDesk. Please call them directly."
   So the online booking button takes the client to a dead end. Their own site is behind Cloudflare, so check the button on their site before the call.

2. Tonia Schmitt Real Estate, De Soto, 636-725-5589.
   Every page returns 503 with "Coming Soon! Your application is being prepared."
   The site is not live. The booking and valuation pages do not work for clients.

3. Executive Real Estate, St. Peters, 636-936-9393.
   The contact page is plain http. The form posts to /contact with no padlock.
   Name and phone travel unencrypted.

4. Jordan Cooper Real Estate Team, Arnold, 636-375-1543.
   The whole site is plain http. The home evaluation form asks for name, street address and phone over http.
   Same problem as 3, on a form that collects a home address.

Could not check (5): Cloudflare bot check, page may be fine for a real visitor
Fallert Dental, Missouri Center for Oral Surgery, Festus Smile Center, STL Mid-County Dental, and the St. Charles Animal Hospital home page.
These need a look on your own browser before any call.

Checked and working (35)
Examples: Parkside Dentistry, Dalin Dental, Oakville Dental Care (forms go to RevenueWell), Jane Otto, Dougherty Orthodontics, Embrace Our World, Chippewa, St. Louis Veterinary Center, First Capitol, Kingsbury (Chckup with Stripe), Heritage (Vetstoria), St. Louis Cat Clinic, AMCMA, Pine Lawn (Carestack), Bryan Road (Vello), Lemay (BalanceCollect pay link), R-L Properties (Square pay link), Helmkamp (old domain redirects to the https site, Ortho2 booking loads), Powerhaus, C4, Bahn, NextDoor, Whittier, Alexander, Patriot, Erker, Walton, Leo Lawrence.

Not worth a call
Mixed content on Lemay, Powerhaus and R-L Properties is only an old image or a Trulia badge, not a form.

What this means for selling
- A dead booking page is rare: 2 real ones in 44. Most offices buy a booking service, and it works.
- The plain http form is more common and easy to explain: "your form sends the name and phone with no lock on the door." Two offices have that here.
- The fault is on the page they already own, so the first question is easy: "did you know your booking page is off?"
- Price for the first reply is the $75 check-only visit, then the $500 cleanup if there is a hack. Both offices above have no hack: this is a settings fix, so quote it as small hourly work, 1 hour, and say what you will change.

Next step
Call the four. Use docs/27-client-call-script.md. Write each call in tracker/leads.csv.

Second run, same day: 105 more sites

List: tracker/site-scan-candidates-2.txt. Raw result: tracker/site-scan-results-2.csv. Merged table: tracker/site-scan-all.csv.
The table also sits in the Google Sheet "Rapid Restore Security - Facebook groups", tab "Site scan Dec 13".
Every 403 and every dead link was opened again in a real browser.

New confirmed problems (5)

5. Scanlon Family Dental, St. Peters, (636) 441-1020. The pay page at paymydentist.net shows "Something Went Wrong! Please contact your dental office for assistance." The Pay Now button is a dead end.
6. Lincoln County Animal Hospital, Troy, 636-528-5099. The Covetrus online scheduling link opens an error page: "Something went wrong".
7. Imperial Animal Hospital, Imperial, (636) 464-0777. The home page carries 16 injected links to casino, crypto and foreign sites. That is spam injection on an old site, not a code break.
8. STL Premier Real Estate, O'Fallon, 636-734-4022. The Search link in the menu goes to a 404 page.
9. My St. Peters Dentist, St. Peters, (636) 477-1000. The old domain now redirects to Piper Hill Dentistry, and the old appointment link is dead.

No padlock (10)
Big Bend Realty, Cottleville Animal Hospital, Gateway Real Estate, Jewell Animal Hospital, Jungermann Dental Care, Kirkwood Real Estate, My Wildwood Dentist, Row & Pucel DDS, The Merle Schneider Group, Total Care Dental.
All serve the page over http even when https answers. Kirkwood Real Estate has no https at all.

Could not check (20)
Mostly Cloudflare robot checks, plus Plahn DDS and Fenton Family Dentistry, whose domains did not answer from this machine.

Running total after 149 sites: 9 confirmed problems, 1 site with no padlock, 20 unchecked, 119 working.
A dead booking page is still rare. There is no easy second pattern: most offices pay for a booking service and it works.

Third run: Warrenton, Wright City and Wentzville

List: tracker/site-scan-candidates-3.txt (32 sites). Raw result: tracker/site-scan-results-3.csv.

New confirmed problem (1)

10. Animal Talk Medical Center, Wentzville, (636) 332-5900. The PetDesk page says the clinic is no longer receiving appointment requests through PetDesk. The online booking button is a dead end, the same fault as St. Charles Animal Hospital.

Could not check (3)
Advanced Dental of Wentzville, Borello and Rieser Dental, Gateway Veterinary Hospital. All behind a Cloudflare robot check.

Correction to the second run
Nine of the ten "no padlock" findings were wrong. My script saw an http address and did not check the redirect. A direct check shows these sites send the visitor to https: Big Bend Realty, Cottleville Animal Hospital, Gateway Real Estate, Jewell Animal Hospital, Jungermann Dental Care, My Wildwood Dentist, Row & Pucel DDS, The Merle Schneider Group, Total Care Dental. They are now marked Works, and their rows are out of tracker/leads.csv.
One stays: Kirkwood Real Estate, 314-805-5963. Its https certificate is self-signed, so a browser shows a warning and the site stays on http. That is a real fault, and a $75 check visit can explain it.

The lesson for the script: an http address is not a fault. The fault is a server that does not redirect, or a certificate a browser rejects.

Running total after 181 sites

| Verdict | Count |
| --- | --- |
| Broken - confirmed | 10 |
| No padlock (http only) | 1 |
| Could not check | 23 |
| Works | 147 |

Call list: 31 offices in tracker/leads.csv.
