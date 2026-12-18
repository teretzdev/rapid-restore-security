Post timer and post pack: Saturday, December 12, 2026

Eight posts, 40 minutes apart. Each one has its own text, so no two groups get the same words.
The links and the copy are in tracker/post-plan-today.csv. Times are Central Time.
Wentzville is not in today's plan: that group takes business posts on Monday, Wednesday and Friday only. It is in the block below, for Monday, December 14.

Schedule

| Time CT | Group | Members | Limit |
| --- | --- | --- | --- |
| 9:00 am | What's Happening in O'Fallon Missouri? | 50.3K | 1 per 30 days |
| 9:40 am | St Louis Small Business (done Dec 12) | 8.3K | 1 per 30 days |
| 10:20 am | St. Louis Business Owners | 12.7K | 1 per 30 days |
| 11:00 am | Small Businesses of Lake St. Louis & Surrounding Areas | 4.6K | 1 per 30 days |
| 11:40 am | Contractors & Businesses of STL/STC | 2.3K | 1 per 30 days |
| 12:20 pm | St Charles 411 | 2.1K | 1 per 30 days |
| 1:00 pm | St. Charles County Small Businesses | 2.0K | 1 per 30 days |
| 1:40 pm | Warrenton/Warren County Missouri Community Group | 22.3K | one post only |

Run the timer (this rings and shows the link and the copy)

    git pull
    python3 tools/post_timer.py

The script waits for each time, rings, and prints the group, the link and the text to paste. Press Enter after each post. It uses Central Time, so the clock on the machine does not matter.

Other ways to run it:

    python3 tools/post_timer.py --list      show all eight posts now, no waiting
    python3 tools/post_timer.py --start 5   start again at post 5 after a break
    python3 tools/post_timer.py --fast      test the script: one every 10 seconds

If you start late, the script shows each passed slot at once. Work down the list in order and do not skip a group.
If the day is over, move the times in tracker/post-plan-today.csv. Do not move the links.

Set a phone timer as a backup

The script only rings on the machine that runs it. Set 8 alarms on your phone too:

1. Open the Clock app, then Alarm.
2. Add 9:00 am, repeat off, label "FB O'Fallon".
3. Add the other times the same way. Use the group name as the label.
4. Keep tracker/post-plan-today.csv open in another tab. It has the link and the copy for each group.

Monday, December 14: Wentzville MO 411

Monday, Wednesday or Friday only, one post per allowed day.
Link: https://www.facebook.com/groups/763482090390936

    A phone that runs hot, drains by noon, and knows where you have been is worth a look.

    I check phones for spy apps and hidden monitoring. You hold the phone, we share the screen, and I never ask for your passcode. I also clean hacked WordPress and store sites for businesses in Wentzville and St. Charles County.

    Rapid Restore Security, (314) 467-0696, teretz@gmail.com, Wentzville MO. The first question is free. Ask me anything about a strange app or a warning page on a site.

For the co-worker or the other agent

You do not need to write anything. Pull the repo and follow the pack.

1. `git pull` on main.
2. `python3 tools/post_timer.py --list` shows the eight posts with links and copy.
3. Work down the list in order. One post every 40 minutes. Do not change the copy: each text is written for its own group.
4. Post from the personal profile, not the business page.
5. After each post, set `Last post` to 2026-12-12 and `Next post` to 2027-01-11 in tracker/fb-groups.csv, and in the Google Sheet tab "Local - St Charles and St Louis", columns L and M. Warrenton gets one post only: set `Last post` and leave `Next post` empty.
6. Commit and push after the group of posts. Do not change docs/pricing.md.
7. If a group rejects the post, says "admin approval", or asks for a fee: stop on that group, write the reason in `Notes`, and go on to the next time slot.

Rules that do not change

- No price in a post. Send the price list in a message when someone asks.
- Business name, phone and email in every post. O'Fallon and St. Louis Small Business require it.
- One post per group per 30 days. Wentzville: Monday, Wednesday or Friday only.
- Warrenton gets this one post, then stop.
- St. Peters and Lake St Louis Neighbors: no ads. Answer questions there only.
- Do not post in the 4 groups that are still waiting for approval.
- If a group already got your post before today, skip it and set `Last post` in the tracker.
