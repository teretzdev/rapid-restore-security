Deploy the site to Cloudflare Pages

For the next agent. Read this before you touch the site.

Status on Dec 11, 2026

Deployed, and the live page matches the repo. `https://rapid-restore-security.pages.dev` serves this repo's `site/`: the headline "Someone may be watching your phone.", the phone triage at $75, the reformat and lockdown at $150 in total, and "Card, Zelle or Venmo". The live page still shows the old $100 triage and the $150 to $200 range until the next deploy.

The owner checked the live page on Dec 11, 2026: title, phone section, `/flyer` and `/report` all good.

The first deploy is done. The steps below are for the next deploy. Run them after every change to `site/`.

What to deploy

- Folder: `site/` only.
- No build step. No framework. Static HTML, CSS and images.
- Do not deploy the repo root. It holds other projects, and its `index.html` is not this business.
- Files that matter: `site/index.html`, `site/flyer.html`, `site/report.html`, `site/app.js`, `site/styles.css`, `site/assets/`.

Option A: dashboard upload

1. Cloudflare dashboard, Workers & Pages, project `rapid-restore-security`.
2. Create a new deployment, then upload assets.
3. Upload the contents of `site/`.
4. Deploy to production.

Option B: Wrangler

    npx wrangler pages deploy site --project-name rapid-restore-security --branch main

Needs `CLOUDFLARE_API_TOKEN` (Cloudflare Pages, Edit) and `CLOUDFLARE_ACCOUNT_ID`. Ask the owner to save both in Freebuff, Settings, Project settings, Secrets. Never put a token in a file or in a message.

Option C: connect the repo

- Repo: `teretzdev/rapid-restore-security`, branch `main`.
- Build command: empty.
- Build output directory: `site`.
- Then every push to `main` deploys.

Check after the deploy

1. `curl -s https://rapid-restore-security.pages.dev | grep -o '<title>[^<]*</title>'` gives "Phone Spy App Checks and Hacked Site Cleanup | Rapid Restore Security".
2. The page has the headline "Someone may be watching your phone." and a `#phone` section.
3. The price table shows `$75` for the phone triage and `$150 in total` for the reformat and lockdown. No range on a phone job, no deep check, no business phone review.
4. `/flyer.html` opens and prints as one US Letter page.
5. `/report.html` opens, and it says a phone check starts with a call, not the form.
6. `docs/pricing.md` still matches the page.

If a check fails, fix `site/`, rebuild `flyer-print.pdf` from `site/flyer.html`, deploy again.

Not your job

- Do not change the prices. The owner settled them on Dec 11, 2026.
- Do not change the phone safety rules.
- The Freebuff copy (`rapid-restore-security-i5g6bd.freebuff.site`) is a preview. It is not the public address. Leave it.
