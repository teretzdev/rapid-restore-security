# T16 spec: the triage flow — step list and branch rules

Sources (repo docs, github.com/teretzdev/rapid-restore-security):
- docs/28-yes-no-call-workflow.md
- docs/29-call-script-review.md (gaps + "The lines to add")
- docs/27-client-call-script.md
- docs/pricing.md

## Goals for the call (doc 29)
1. One path. Every caller leaves with a price, a next step, or a time to call back.
2. Answer the caller's real question first.
3. Safety before money. Phone before site when a person may be in danger; site before phone when a live warning page is losing sales.
4. Never quote custom work on the phone; always give one honest small step.
5. Safety beats the sale.

## Step list (doc 28, with doc 29's lines applied)

Step 1: Is it about a phone?
- Yes, and nothing else -> step 2.
- Yes, and a website too -> step 2 first if a person may be in danger, else step 6 first (order rule).
- No, a website or a computer -> step 6.

Step 1a: Is the warning a message? (email, text or call that says the site is hacked)
- Yes -> ask for the message. Do not click the link. Check the sender and the link, free, within 10 minutes.
- The message is fake -> say so. Sell nothing. Point at the real signs in step 7.
- The message is real -> step 7.

Step 2: Do they own the phone, and can they unlock it?
- No -> stop. We only check a phone the owner controls. Say why: doc 25.
- Yes -> step 3.

Step 3: Does anyone else know the passcode, or the Apple or Google password?
- Yes -> safety first. Give the hotline (1-800-799-7233, or text START to 88788). Do not remove anything yet. Then step 4.
- No -> step 4.

Step 4: Are they afraid of someone?
- Yes -> hotline and a safety plan before any removal.
- No -> step 5.

Step 5: Book the $100 triage (then cleanup $150 to $200 in total if something is found).
- The triage finds something to remove -> cleanup.
- Nothing found -> say what you saw, say you cannot prove the phone is clean, and give the next steps.
- More than one phone, or work phones -> quote after the triage.
- The phone account is not theirs (e.g. hand-me-down) -> a new Apple or Google account and a reset, quoted as its own job.

Step 6: Did they get a message that says the site is hacked?
- Yes -> step 1a first.
- No -> step 7.

Step 7: Do they see a hack? (warning page, redirect, admin they did not make, card charges)
- No -> $75 check-only visit.
- Yes, or not sure -> step 8.

Step 8: Is it a custom platform, or more than one site or server?
- No, and they know the platform -> $500 flat cleanup.
- Yes, or "I don't know" -> $100 triage first, then a quote with a written cap.

Step 9: Are cards or customer data involved?
- Not sure -> treat it as yes.
- Yes -> report and notice letter.
- No -> playbook, then the report.

## Branch rules that had to be added (doc 29, "The lines to add")
1. "Phone, site, or both?" Then: safety first, then the live warning page, then the rest.
2. A free 10-minute step: "Send me the message. I will tell you if it is real before you pay anything."
3. "I don't know" is an answer. Write it down and move on. Do not repeat the question. For a site, treat an unknown platform, unknown cards and an unknown owner as yes.
4. "If you are not sure the account is yours, tell me. That changes the job."
5. For a shared fear: "You do not have to be in danger to call the hotline. They help with a plan."
6. "The owner is not on this call? Then we book a time when the owner is here." No quote until then.
7. "Money is tight? Payday is a date. I hold the quote until then." No discount.
8. One order rule: a live warning page and card charges come before a phone, unless a person may be in danger.
9. One recap at the end of every call, in writing, with the next step and the date.

## End of every call
- Say the price again, in one sentence (pricing.md).
- Send the quote, the permission line or the form, and a written recap with the next step and the date (docs 27, 10).
- Write the lead row the same day (doc 17).
- Money is tight? A payday is a date. Hold the quote until then. Never discount.
