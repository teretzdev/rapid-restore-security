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
