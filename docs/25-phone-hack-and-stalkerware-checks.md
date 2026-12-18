Phone hack and stalkerware checks: new service line

Status: live offer. The prices are in docs/pricing.md as of Dec 11, 2026. Quote only those numbers.

Why this fits

The website work already sells "find out what is wrong before you pay". A phone check is the same promise for a device people carry all day. Two groups ask for it:

- A person who thinks a partner, ex, or family member watches their phone.
- A small business owner whose phone holds email, banking, and customer texts.

What we sell

1. Phone triage, remote. One phone, 30 to 45 minutes on a video call. We walk the owner through the settings, look for monitoring apps, profiles and admin rights, and say what we found. $75, and the $75 comes off the reformat and lockdown.
2. Reformat and lock down. When the triage shows the phone needs it, we remove the monitoring app, a profile or admin rights together, then wipe the phone, restore it clean, and secure the accounts again, after a safety plan. $150 in total, and the $75 triage comes off. Screenshots and a short written report are included, for the client, a lawyer or the police.
3. More than one phone, or phones that carry work mail and customer data: quoted after the triage. Check each phone for monitoring apps, old management profiles and shared accounts.

What we check (user-level, standard settings)

iPhone (paths checked against Apple Support, Dec 2026):
- Settings > General > VPN & Device Management: unknown profiles or management profiles.
- Settings > Privacy & Security > Safety Check: who has access, Manage Sharing & Access, Emergency Reset.
- Family Sharing members and Screen Time limits.
- Settings > [your name] > Devices: unknown devices.
- Location sharing in Find My and in Messages.
- iOS version, and signs that the phone is jailbroken.

Android (menu names differ by maker):
- Google Play Protect scan result.
- Search Settings for "Device admin apps". Stock Android: Settings > Security and privacy > More security settings > Device admin apps. Samsung: Settings > Security and privacy > Other security settings > Device admin apps.
- Accessibility, notification access, and usage access: apps that should not be there.
- Apps installed from outside the Play Store.
- Work profile or management app that the owner did not set up.
- Developer options and root state.
- Google account devices, and Find My Device sharing.

Both:
- Known stalkerware and spy app names, checked against a list of about 40.
- Who the phone shares location with right now.
- Shared accounts: one Apple or Google account on two phones, a family plan, a shared password manager.

What we do not do, and say so in writing

- We do not install monitoring software, and we do not help anyone watch another person.
- We only check a phone the client owns and controls. We ask for a one-line written permission before we start, and we keep it.
- We cannot find nation-grade spyware that hides below the operating system. That needs a forensic lab. If the client needs that, we say so and stop.
- We can say what we saw. We cannot say the phone is clean. These are settings-level checks, and they miss the rarest spyware.
- We do not give legal advice, and we do not promise the phone is clean forever.
- A rooted or jailbroken phone cannot be trusted. The answer there is a factory reset, not a cleanup.

Safety rules (these are not optional)

Sources: Coalition Against Stalkerware (stopstalkerware.org), NNEDV Safety Net (techsafety.org), FTC (consumer.ftc.gov).

- Removal can alert the abuser and raise the danger. Before we delete anything, the client needs a safety plan. If they do not have one, we give them the hotline first: 1-800-799-7233, text START to 88788, thehotline.org.
- Evidence first. Screenshots and notes before any change, if it is safe to take them.
- Never use the suspect phone to call for help, search for help, or email us. Use another device.
- If the person is in danger, we stop the technical work and help them reach an advocate. Safety beats a clean phone.
- Do not tell a client to "just delete the app" in a message. Ask first whether deleting it is safe.

Prices (in docs/pricing.md)

| Service | Price | Notes |
| --- | --- | --- |
| Phone triage, remote, one phone | $75 | 30 to 45 minutes, findings in plain words. Credited against the reformat and lockdown |
| Reformat and lock down, after the triage | $150 in total | The $75 triage comes off. Screenshots and a short report included |
| More than one phone, or phones that carry work mail | Quoted after the triage | Never quoted on the phone |
| Rush, same day | +$150 | Same rush rule as the website work |

Send the price by message only, and say "I will send the price list" in any post. No price in a group post.

The line to paste in a message, word for word:

"Think your phone has been hacked? A remote check is $75. If it needs a full reformat and lockdown, that is $150 in total, and the $75 check comes off the price."

How a job runs

1. First message: ask three questions. Do you own the phone? Do you share an Apple or Google account with anyone? Is anyone else able to unlock it?
2. If the person says they are afraid of someone: give the hotline, and ask if they have a safe device. Do not book the session until they say they are safe to look.
3. Video call. The owner holds the phone and taps. We guide and watch. We never ask for a password.
4. Write down what we saw, with screenshots if the client agrees.
5. Give the next steps in order: change the important passwords from a safe device, turn on two-factor, check who is in the account, then decide about the phone.
6. If the phone must be reset: reset it, and do not restore from a backup. Set up fresh, then add back only the apps they need.

Marketing copy (no price)

Short post, for a local group:

"Your phone can be watched without you knowing. A monitoring app can show your texts, your location and your photos to someone else, and it takes five minutes to install.

I check phones for hidden monitoring apps, unknown profiles and admin rights, and I show you what is sharing your location. If something is there, I help you plan the safe way to remove it. If you are in danger, call the National Domestic Violence Hotline first: 1-800-799-7233.

Rapid Restore Security, (314) 467-0696, teretz@gmail.com, St. Charles County and St. Louis. Remote anywhere in the US."

Tooling decision (Dec 11, 2026)

We looked at running this checklist with Hermes Agent, the open-source agent from Nous Research. It has a security skills category (1password, oss-forensics, sherlock, unbroker, web-pentest) and plugins such as hermes-security and snyk.

Those tools read code, repositories and websites. None of them reads a phone. So Hermes cannot do the phone check itself.

Where it can help:

- The website side of the business: an authorized check of a client site, and faster report writing.
- Drafting the customer report from notes the technician writes by hand.

Where it must not be used:

- No client phone data goes into an agent or a cloud model. The promise is private work.
- The phone check stays a person on a video call, with a local script or the printed checklist.
- No agent runs unattended on a machine that holds other people's data.

Next steps

- Approve or change these prices.
- Add a section to the site with the same copy, and a line on the flyer.
- Add "Phone check" to the lead sheet as a service, so leads can be tagged.
- Build a local Android check script (adb, read-only) for the triage. Nothing leaves the laptop.
