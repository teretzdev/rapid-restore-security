# QA: doc 29 nervous-caller test call

Scope: the triage flow built in T17 (`triage-flow.json`) and wrapped as a Thoth agent in T18 (`triage-agent.json`), walked against the test call in `docs/29-call-script-review.md`. This is a QA task: exercise the product, write what was found, fix nothing unless asked.

Checks run first (both pass):

- `python3 check_flow.py triage-flow.json` → `OK: triage flow valid (12 steps)`
- `python3 check_agent.py` → `OK: triage agent valid (flow steps: 12)`

These confirm: every step allows "I don't know"; the recap is last and contains "one sentence", "written recap", "next step", "date"; all step links resolve; no cycles.

Scenario (docs 29): a woman in her 40s, small business, phone and site both suspect, money tight. Phone battery dies by lunchtime. Her ex knew she was at her sister's last weekend and she never told him; he is not violent, just turns up. A customer reported a red warning on her website. She got an email that says it is from Google, saying her site is hacked, but it went to her junk folder and it wants her to click a link. She asks: "Is it my phone, or the site, or my laptop? I don't have a lot of money. I just need to know what's real."

## Walk through the flow steps

| Flow step | Question | Caller answer | Flow handling |
| --- | --- | --- | --- |
| s1 | "Is it about a phone?" | "Both. And maybe my laptop." | "Both" + a site too triggers the order rule note: safety first, then the live warning page, then the rest. A laptop has no third branch (gap, below). |
| s2 | "Do they own the phone, and can they unlock it?" | "It was my daughter's. Her Apple account is still on it. I do not have that password." | Account not hers: rule "The account is not theirs (e.g. hand-me-down)? A new Apple or Google account and a reset, quoted as its own job." |
| s3 | "Does anyone else know the passcode, or the Apple or Google password?" | "I don't know if he knows it. I changed it in March." | "I don't know" is an answer: written down and move on; the question is not repeated (every step has `unknown_allowed: true`). |
| s4 | "Are they afraid of someone?" | "He's not violent. He just turns up." | Yes/no misses the middle; the shared-fear line applies: "You do not have to be in danger to call the hotline. They help with a plan." |
| s5 | "Book the $100 triage (then cleanup $150 to $200 in total if something is found)." | "I can't do $100 today. Payday is the 20th." | Payday hold: "Money is tight? Payday is a date. Hold the quote until then. Never discount." Quote held until payday (the 20th); no discount. |
| s6 | "Did they get a message that says the site is hacked?" | "It says Google, but it went to junk, and it wants me to click a link." | Yes -> s1a (message check first). |
| s1a | "Is the warning a message?" | (the Google email claiming hacked) | Yes -> s1a_msg: "Send me the message. I will tell you if it is real before you pay anything." Free, within 10 minutes; do not click the link. |
| s1a_msg | "Send me the message. I will tell you if it is real before you pay anything." | (result not given in the test call) | If fake -> stop (sell nothing, point at the real signs in s7). If real -> s7. |
| s7 | "Do they see a hack?" | "A customer saw a red warning on my website." | Yes -> s8. |
| s8 | "Is it a custom platform, or more than one site or server?" | "I don't know what it runs on." | Unknown is an answer: for a site, unknown platform is treated as yes -> $100 triage first, then a quote with a written cap. |
| s9 | "Are cards or customer data involved?" | "I don't know if it takes cards. My nephew set that up." | Unknown is treated as yes (per the T16 rule). |

Other scenario details not on the step path:

- Site owner not on call: "My nephew built it. He's in the Navy and has no phone for two weeks." Rule: "The owner is not on this call? Then we book a time when the owner is here. No quote until then."
- "When did it start, and did anything change?" -> "I don't know. Maybe Tuesday?" Not asked (rule: do not ask for facts the caller cannot know).
- "I need to talk to my husband first." No hold path, no callback time.

## Breaks from doc 27/28 and their status

| # | Break | Status in the flow |
| --- | --- | --- |
| 1 | "Is this about a phone, or a website?" -> "Both. And maybe my laptop." No third branch, no order rule | Partially handled: order rule present (s1 note); a laptop still has no branch (gap). |
| 2 | "Do you own the phone, and can you unlock it?" -> "It was my daughter's. Her Apple account is still on it." No branch for that | Handled by rule: account not theirs -> new Apple/Google account and reset, quoted as its own job. |
| 3 | "Does anyone else know your passcode or account password?" -> "I don't know if he knows it." No "I don't know" answer | Handled: "I don't know" is an answer everywhere (check_flow.py asserts `unknown_allowed: true` on every step). |
| 4 | "Are you afraid of someone?" -> "He's not violent. He just turns up." Yes/no misses the middle | Handled by the shared-fear line and the s4 note. |
| 5 | Price $100 triage -> "I can't do $100 today. Payday is the 20th." No hold, no payment date, no free step | Handled by payday hold rule; no discount; quote held until payday. |
| 6 | Site: "Who owns it, can you give me a login?" -> "My nephew built it. He's in the Navy and has no phone for two weeks." Owner not on call | Handled by rule: book a time when the owner is here; no quote until then. |
| 7 | Site: "When did it start, and did anything change?" -> "I don't know. Maybe Tuesday?" Question needs a fact she does not have | Not asked (gap). |
| 8 | "It says Google, but it went to junk, and it wants me to click a link." No step to check whether the message is real | Handled: message check (s1a -> s1a_msg) is free, within 10 minutes, do not click the link. |
| 9 | Step 1: phone or website? -> "Both, plus a laptop." No "both" branch, no order rule | Partially handled: order rule present; laptop still has no branch (gap). |
| 10 | Step 6: do they see a hack? -> warning seen, email may be fake. "Yes" goes to $500, "No" goes to the $75 check; the right first move, verify the message, is not on the map | Handled: message check (s1a) comes before the hack/platform steps; s7 No -> $75 check-only visit (terminal); s8 No (known platform) -> $500 flat cleanup (terminal). |
| 11 | Step 7: custom platform, or more than one site? -> "I don't know what it runs on." Workflow treats unknown as no | Handled: unknown is an answer; unknown platform on a site treated as yes -> $100 triage first, then a quote with a written cap. |
| 12 | Step 8: cards or customer data? -> "I don't know if it takes cards." Unknown is not treated as yes | Handled: unknown treated as yes (s9 note). |
| 13 | Step 5: phone cleanup, $150 to $200 -> The account belongs to her daughter. Real fix is a new Apple ID and a reset. Not in the cleanup list | Handled by rule: account not theirs -> new Apple/Google account and reset, quoted as its own job. |
| 14 | Any branch -> "I need to talk to my husband first." No hold path, no callback time | Not handled (gap). |

## Open gaps (not fixed, per "fix nothing unless asked")

1. No third branch for "phone + site + laptop".
2. No question for "when did it start?" (unknown start date is not asked).
3. No hold path / callback time when the caller needs to talk to someone first.
4. The fear question does not capture the "shared fear" middle beyond the rule text; the hotline line still needs the spoken line.

## Conclusion

The flow data covers the doc 29 "lines to add" (I don't know is an answer, message check, order rule, payday hold, not-owner rules, recap requirements) as data and rules; the scenario walk shows each rule firing on the nervous caller. The remaining gaps are listed above and are unchanged by this QA.
