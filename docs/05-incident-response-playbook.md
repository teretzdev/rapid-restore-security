Incident Response Playbook

Your step-by-step for every job, so it's the same quality every time.

0. Before you touch anything

•  Signed authorization in hand, listing every system you'll touch

•  Intake form filled in

•  Start a timeline: write the time and what you did at every step

1. Triage (first 30 minutes)

•  Confirm the symptoms yourself (redirects, warnings, rogue users, skimmer code)

•  Check Google Safe Browsing and blocklist status

•  Decide: card skimming or data theft? If yes, tell the client right away that they may have notice obligations, and keep evidence carefully

2. Preserve evidence

•  Full backup of files and database before changes

•  Copy the server, access and error logs

•  Note file modification dates on suspicious files

3. Contain

•  Put the site in maintenance mode if it's harming visitors

•  Remove unknown admin accounts; reset all admin, hosting, database, SFTP and API passwords

•  Revoke API keys and payment tokens that may be exposed (with the client)

4. Find the entry point

•  Out-of-date or abandoned plugins and themes, file manager plugins, nulled software

•  Weak or reused passwords, exposed admin pages

•  Vulnerability scan of the authorized systems only

•  Check logs for the first suspicious request

5. Clean

•  Replace core files with clean copies

•  Remove injected code from files and database, hidden admin users, scheduled tasks and cron backdoors

•  Remove or replace the vulnerable plugin or theme

•  Rescan until clean

6. Harden

•  Updates for core, plugins, themes and server software

•  2FA on every admin; least-privilege accounts

•  Firewall rules, correct file permissions, XML-RPC and file editing off where not needed

•  Working backups, and test a restore

7. Recover

•  Bring the site back online and test checkout, forms and email

•  Submit Google and blocklist review requests

8. Report and close

•  Write the incident report (template in this folder)

•  Recommend the monitoring plan

•  Send the invoice and ask for a review

•  Delete client data copies on schedule
