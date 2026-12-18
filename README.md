# Rapid Restore Security

Cyberattack clean-up and recovery business kit. Owner: Jason James. Based near Warrenton, MO, serving St. Louis. Draft, Dec 10, 2026.

What the business does: phone checks for spy apps and hidden monitoring, and emergency clean-up for hacked websites, web servers and office computers, then ongoing monitoring. Flat prices, written report every job. The phone check leads every page, flyer, ad and post.

This repo is the shared source of truth. The original documents live in the Google Drive folder "Incident Response Business". Chats work from this repo, not from Drive.

## Start here

[`docs/21-startup-steps-and-links.md`](docs/21-startup-steps-and-links.md) is the free and cheap path: name check, LLC, EIN, bank, free counselling, contract review, tools, flyer printing. Do that first. It also holds the name check result of Dec 10, 2026.

## Live site

https://rapid-restore-security.pages.dev

Hosted on Cloudflare Pages. The site is `site/` in this repo, served by `worker.js` through `env.ASSETS`. To change the site: edit `site/`, deploy with the manifest `sites.manifest.json`, then publish.

The same `site/` folder also builds on Freebuff Sites (site `i5g6bd`), which is a preview copy, not the public address. The page was deployed to Cloudflare Pages on Dec 11, 2026, and it matches the repo. For the next deploy, see [`DEPLOY.md`](DEPLOY.md).

Print page: `/flyer.html` on the live site. On Samsung DeX, use Chrome, then Print, then Save as PDF. It is set for US Letter at 100% and fits one page.

## One price list

`docs/pricing.md` is the only place a price lives. Docs 01, 09, 11, 18, 20, the site and the videos all follow it. Change the price list first, then the quote, the site, the flyer and `content.json`.

## Videos

Four social cuts sit in this repo. The voice files are committed, so a clone
renders with sound.

| Folder | Cut |
|--------|-----|
| `flyer-remotion/` | 32 s vertical, 32 s square, 15 s ad (Remotion) |
| `flyer-hyperframes/` | 32 s vertical (HyperFrames) |

`content.json` is the one place for the video prices, phone, hours, email,
promises and voice lines. The voice sets the scene times: `tools/build_vo.py`
measures each clip and writes `flyer-remotion/audio/timing.json`. The Remotion
cuts, the HyperFrames cut and the captions all read those two files.

From a fresh clone:

```bash
cd flyer-remotion && npm install && cd ..
tools/render_cuts.sh          # all four cuts, with voice and captions
```

If you change `content.json`, install the voice tool once with
`tools/setup_voice.sh`, rebuild with `python3 tools/build_vo.py`, then render
again. Details: `flyer-remotion/README.md`.

## Documents

| # | File | What it is |
|---|------|-----------|
| 01 | [docs/01-business-plan-and-offer.md](docs/01-business-plan-and-offer.md) | Services, why clients pick us, risks |
| 02 | [docs/02-business-setup-checklist.md](docs/02-business-setup-checklist.md) | LLC, EIN, bank, insurance, tools, presence |
| 03 | [docs/03-service-agreement.md](docs/03-service-agreement.md) | Contract and authorization to work (template) |
| 04 | [docs/04-client-intake-form.md](docs/04-client-intake-form.md) | First-call questions and access list |
| 05 | [docs/05-incident-response-playbook.md](docs/05-incident-response-playbook.md) | Step-by-step for every job |
| 06 | [docs/06-incident-report-template.md](docs/06-incident-report-template.md) | Report for the client, insurer or processor |
| 07 | [docs/07-monitoring-plan-terms.md](docs/07-monitoring-plan-terms.md) | $100 per month per site, what is included |
| 08 | [docs/08-marketing-launch-plan.md](docs/08-marketing-launch-plan.md) | First 30 days |
| 09 | [docs/09-quote-and-invoice-templates.md](docs/09-quote-and-invoice-templates.md) | Quote and invoice wording |
| 10 | [docs/10-client-message-templates.md](docs/10-client-message-templates.md) | Replies for each stage of a job |
| 11 | [docs/11-one-page-website-copy.md](docs/11-one-page-website-copy.md) | The website text, and what the site is built from |
| 12 | [docs/12-evidence-and-timeline-kit.md](docs/12-evidence-and-timeline-kit.md) | How to keep evidence and write the timeline |
| 13 | [docs/13-data-breach-notice-letter.md](docs/13-data-breach-notice-letter.md) | Notice letter (template) |
| 14 | [docs/14-partner-and-white-label-agreement.md](docs/14-partner-and-white-label-agreement.md) | Deal with agencies and IT shops |
| 15 | [docs/15-privacy-and-records-retention-policy.md](docs/15-privacy-and-records-retention-policy.md) | Data handling and deletion schedule |
| 16 | [docs/16-case-story-and-review-kit.md](docs/16-case-story-and-review-kit.md) | Case story and review asks |
| 17 | [docs/17-lead-tracker.md](docs/17-lead-tracker.md) | Lead sheet and fields |
| 18 | [docs/18-pricing-rules-and-response-times.md](docs/18-pricing-rules-and-response-times.md) | Rules for odd jobs and response times |
| 19 | [docs/19-gamma-deck-outline.md](docs/19-gamma-deck-outline.md) | Slide outline for Gamma |
| 20 | [docs/20-flyer-your-website-just-got-hacked.md](docs/20-flyer-your-website-just-got-hacked.md) | Flyer, version 4, phone checks first |
| 21 | [docs/21-startup-steps-and-links.md](docs/21-startup-steps-and-links.md) | Free and cheap first steps, with links, fees and the name check result |
| 27 | [docs/27-client-call-script.md](docs/27-client-call-script.md) | One-page script for a client call, phone first |
| 28 | [docs/28-yes-no-call-workflow.md](docs/28-yes-no-call-workflow.md) | Yes/no call path, with a link for each branch |
| 29 | [docs/29-call-script-review.md](docs/29-call-script-review.md) | Goals for a call, a test call, and the gaps in docs 27 and 28 |
| 30 | [docs/30-facebook-marketplace-listing.md](docs/30-facebook-marketplace-listing.md) | Facebook Marketplace ad, three versions, setup fields and the first reply |
| - | [docs/pricing.md](docs/pricing.md) | The one price list |

Brand: [logo.svg](logo.svg)

## Site files

| File | What it is |
|------|-----------|
| [site/index.html](site/index.html) | One page: phone checks first, then website signs, services, prices, about, questions, contact |
| [site/report.html](site/report.html) | Intake, doc 04 questions. It says a phone check starts by phone, not with the form |
| [site/flyer.html](site/flyer.html) | Printable flyer, version 4, phone checks first, US Letter, one page |
| [site/styles.css](site/styles.css) | Dark navy and green, mobile first |
| [site/app.js](site/app.js) | Builds the intake summary and opens the mail app. No backend, nothing stored |
| [site/assets/logo.svg](site/assets/logo.svg) | Logo |
| [worker.js](worker.js), [sites.manifest.json](sites.manifest.json) | Static hosting on Freebuff Sites |

## Tracker

[`tracker/leads.csv`](tracker/leads.csv) has the columns from doc 17, ready to import into Google Sheets. Delete the example row first.

The intake form does not store anything. It makes a plain-text summary and opens the visitor's mail app to teretz@gmail.com. If that gets busy, swap it for a form service with a free tier.

## Rules to keep

- Get the signed service agreement before you scan or touch a client system. See 03 and 04.
- Never promise a finish time. Promise when work starts.
- Offer the monitoring plan at the end of every clean-up. That is the steady income.
- A lawyer must review 03, 13, 14 and 15 before use.
- Do not cut the price because money is short. Offer the $75 check or the $100 triage.

## For a new chat

Read the document you need from `docs/`. Put new or changed documents here first, then copy them back to the Drive folder if the client-facing copy must match. After a price change, check the site, the flyer and the tracker for the old number.
