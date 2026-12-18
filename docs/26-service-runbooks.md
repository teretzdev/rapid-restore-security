Service runbooks and checklists, all tiers

Purpose: one page per service, so any technician or a co-worker can run the job the same way. Prices come from docs/pricing.md. If a number here does not match that file, pricing.md wins.

Three rules for every job

1. Send the quote before you touch anything. Quote the start time, never the finish time.
2. Take evidence before you change anything. Screenshots or copies of the files, with dates.
3. Go slow on removal when a person is watching. On a phone or a home computer, the person may be in danger. Ask before you delete.

Common intake (5 questions, every job)

- What do you see: a warning page, a Google message, a host email, a customer complaint, or a bill?
- Who owns the site or the device, and can you give me the login?
- When did it start, and did anything change that day?
- Do you have a backup, and when was it made?
- Has anyone else worked on this, or asked you for money already?

Write the answers in the lead row (tracker/leads.csv) before you start.

Tier 1: Check-only visit, $75

Client gets: a look, a straight answer, no cleanup.

- [ ] Ask the 5 intake questions.
- [ ] Ask for a temporary admin login. Never use the owner's own password.
- [ ] Check the outside first: blocklist status, certificate dates, login page open to the world, plugin and core versions.
- [ ] Check the inside: users, last logins, recent file changes, scheduled tasks, mail settings.
- [ ] Write 5 to 8 lines: what I checked, what I found, what I did not find, and the next step.
- [ ] Send the quote if work is needed.

Stop and requote: if you find a web shell, a card skimmer, or mail sending spam. That is a cleanup, not a check.

Time: 45 minutes. If it runs longer and work is needed, move to paid triage.

Tier 2: Paid triage, $100, up to 45 minutes

Client gets: a scope and a fixed price for a custom or unclear job. The $100 is credited if the work goes ahead.

- [ ] Ask the 5 intake questions, plus: who built the site, and do you have the code?
- [ ] Open the files and name the platform, the PHP version, and the database.
- [ ] Count the sites on the server, the mail accounts, and the login users.
- [ ] Write the scope in 6 lines: what is included, what is not, the hours, and the cap.
- [ ] Send the quote with a written cap, for example "not more than $1,500 without your written approval".
- [ ] Write the triage result in the lead row.

Stop and requote: scope changes, a second server appears, or the code is not available.

Tier 3: Emergency cleanup, $500 flat, WordPress and common store platforms

Client gets: the malware gone, the door closed, a short written report.

- [ ] Take a full backup of files and database before any change. Keep it for 30 days.
- [ ] Change every password: host, database, WordPress admin, FTP, mail. From a clean device.
- [ ] Turn on two-factor for the admin account.
- [ ] Find the way in: old plugin, stolen password, rogue admin user, infected theme file.
- [ ] Remove the malware, the rogue users, the fake plugins, and the injected lines.
- [ ] Update core, theme, and plugins. Remove the ones nobody uses.
- [ ] Check for a card skimmer on store checkout pages, and for mail sending spam.
- [ ] Ask to be removed from the blocklist, or sell the $100 blocklist cleanup.
- [ ] Test: pages load, forms send, checkout works, admin login works.
- [ ] Send the report: what was found, what was changed, the must-do list, and the 30-day warranty terms.
- [ ] Offer the $100 per month monitoring plan.

Stop and requote: more than one site on the account, a custom platform, or a card skimmer that ran for days and needs a report.

Must-do list for the client (warranty needs it): 2FA on, no shared admin login, updates weekly, backup daily off the server, remove unused plugins.

Tier 4: Custom site recovery, from $750

Same as tier 3, plus:

- [ ] Read the custom code, not just the CMS.
- [ ] Find the entry point in code, and fix the pattern, not only the file.
- [ ] Quote after triage. With a cap in writing.

Tier 5: Web server cleanup and hardening, $750 first server

- [ ] Back up every site and the database server.
- [ ] Inventory the sites, the cron jobs, the SSH keys, and the mail accounts.
- [ ] Remove web shells and odd files outside the site folders, for example in /tmp and /uploads.
- [ ] Update the panel, the web server, PHP, and the database.
- [ ] Close what is open: directory listing, old PHP versions, database root access from outside.
- [ ] Add a firewall rule set and fail2ban or the host equivalent.
- [ ] Each extra site on the same server: $125. Each extra server: $500.
- [ ] Send the report with the site list and what changed on each.

Tier 6: Forensics report, $250

Client gets: a written record they can give to a lawyer, an insurer, or a payment processor.

- [ ] Do not clean anything until the evidence is copied.
- [ ] Copy the logs, the database, the files, and the access records with dates.
- [ ] Write the timeline: first sign, what ran, what data was touched.
- [ ] Say what is known, what is likely, and what is unknown. No guesses as facts.
- [ ] Send a PDF. Keep a copy for 12 months.

Note: this report is not legal advice. Say that in the first line.

Tier 7: Office computer cleanup, $150 first computer, $100 each extra

- [ ] Ask: did someone open an attachment or plug in a USB stick?
- [ ] Disconnect from the network before you look.
- [ ] Copy the user files. Do not copy the programs.
- [ ] Scan, then remove. If ransomware: do not pay, and tell the client files may not come back.
- [ ] Wipe and reinstall when the machine cannot be trusted.
- [ ] Change the mail, bank, and Microsoft or Google passwords from a clean device.
- [ ] Report: what was found, what was reinstalled, and what is missing.

Tier 8: Monitoring plan, $100 per month per site

- [ ] Record the site list, the contact, and the payment date.
- [ ] Weekly: core and plugin updates, backup check, uptime, blocklist check.
- [ ] Monthly: login users, file changes, mail reputation, and a 5-line note to the client.
- [ ] Yearly check of the price against the hours (see pricing.md).
- [ ] If something is found: tell the client the same day, and quote the cleanup.

Tier 9: Blocklist cleanup and follow-up checks, $100

- [ ] List every blocklist that flags the site, with the date.
- [ ] Send the removal request for each one.
- [ ] Check again in 3 days, then in 7 days. Send the result.
- [ ] If the site is still infected, stop: this is a cleanup first.

Tier 10: Hourly work after triage, $125 per hour, 15-minute steps

- [ ] Agree the cap in writing before you start.
- [ ] Send a note every hour: what you did, and the time used.
- [ ] Stop at the cap. Send a new quote if more is needed.

Extras

- On-site visit, St. Louis area: +$150 per visit. Farther out: quote it. Remote is the default.
- Rush: +$150 for after hours, a weekend, or the front of the line. This includes phone work.
- Partners: 15% off for white-label, or a 10% referral fee. Never both.

Tier 11: Phone triage, $75

Client gets: a 30 to 45 minute video call, one phone, findings in plain words. The $75 comes off the reformat and lockdown.

- [ ] Ask the safety questions first: do you own the phone, do you share an Apple or Google account, can anyone else unlock it, and are you afraid of someone?
- [ ] If the answer to the last one is yes: give the hotline (1-800-799-7233, text START to 88788). Stop until the person has a safety plan and a safe device.
- [ ] iPhone: Settings > General > VPN & Device Management, Settings > Privacy & Security > Safety Check, Settings > [name] > Devices, Family Sharing, Find My sharing.
- [ ] Android: Play Protect, Device admin apps, Accessibility, Notification access, Usage access, apps installed from outside the store, root state.
- [ ] Both: who the phone shares location with, and whether one account is on two phones.
- [ ] Say what you saw. Say clearly that you cannot prove the phone is clean.
- [ ] Give the next steps in order: passwords from a safe device, 2FA, account review, then decide about the phone.

Tier 12: Reformat and lock down, $150 in total, less the $75 triage

Client gets: the monitoring app, profile or admin rights removed, then a wipe and a clean restore, with the accounts secured again, after a safety plan.

- [ ] Do not remove anything until the client has a safety plan and a safe device.
- [ ] Take screenshots of each finding, with the date, if it is safe to take them.
- [ ] Android only, optional: run tools/phone_check_android.sh with USB debugging on, and keep the log file.
- [ ] Written summary: what was found, what was removed, and the next steps in order.
- [ ] Never upload the log or the screenshots to a cloud service or an AI agent.

Tier 13: More than one phone, or phones that carry work mail, quoted after the triage

- [ ] Quote each extra phone or the group as one job, after the triage. Never on the phone.
- [ ] Check the mail account, the shared password vault, and the location sharing.
- [ ] Written summary for the owner: the risk, the fix, and a date to check again.

End of every job

- [ ] Update the lead row: service, price, date, and where the lead came from.
- [ ] Send the report the same day, or say when it will come.
- [ ] Ask for a review, but only after the site or phone works.
- [ ] Offer monitoring to every cleanup client.
- [ ] Keep the evidence for 30 days, or 12 months for a forensics report.
