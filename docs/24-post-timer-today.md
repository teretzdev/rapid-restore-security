Post timer and post pack: Friday, December 11, 2026

Nine posts today, 40 minutes apart. Each one has its own text, so no two groups get the same words.
The links and the copy are in tracker/post-plan-today.csv. Times are Central Time.

Schedule

| Time CT | Group | Members | Limit |
| --- | --- | --- | --- |
| 1:40 pm | What's Happening in O'Fallon Missouri? | 50.3K | 1 per 30 days |
| 2:20 pm | Wentzville MO 411 | 45.5K | 1 per allowed day (Mon, Wed, Fri) |
| 3:00 pm | Warrenton/Warren County Missouri Community Group | 22.3K | one post only |
| 3:40 pm | St. Louis Business Owners | 12.7K | 1 per 30 days |
| 4:20 pm | St Louis Small Business | 8.3K | 1 per 30 days |
| 5:00 pm | Small Businesses of Lake St. Louis & Surrounding Areas | 4.6K | 1 per 30 days |
| 5:40 pm | Contractors & Businesses of STL/STC | 2.3K | 1 per 30 days |
| 6:20 pm | St Charles 411 | 2.1K | 1 per 30 days |
| 7:00 pm | St. Charles County Small Businesses | 2.0K | 1 per 30 days |

Run the timer (this rings and shows the link and the copy)

    git pull
    python3 tools/post_timer.py

The script waits for each time, rings, and prints the group, the link and the text to paste. Press Enter after each post. It uses Central Time, so the clock on the machine does not matter.

Other ways to run it:

    python3 tools/post_timer.py --list      show all nine posts now, no waiting
    python3 tools/post_timer.py --start 5   start again at post 5 after a break
    python3 tools/post_timer.py --fast      test the script: one every 10 seconds

If the day is over, move the remaining times in tracker/post-plan-today.csv. Do not move the links.

Set a phone timer as a backup

The script only rings on the machine that runs it. Set 9 alarms on your phone too:

1. Open the Clock app, then Alarm.
2. Add 1:40 pm, repeat off, label "FB O'Fallon".
3. Add the other times the same way. Use the group name as the label.
4. Keep tracker/post-plan-today.csv open in another tab. It has the link and the copy for each group.

For the co-worker or the other agent

You do not need to write anything. Pull the repo and follow the pack.

1. `git pull` on main. Get commit with the message "Add the Dec 11 post timer and post pack".
2. `python3 tools/post_timer.py --list` shows the nine posts with links and copy.
3. Work down the list in order. One post every 40 minutes. Do not change the copy: each text is written for its own group.
4. Post from the personal profile, not the business page.
5. After each post, set `Last post` to 2026-12-11 and `Next post` to the date in the plan for that group, in both of these:
   - tracker/fb-groups.csv (`Last post`, `Next post`)
   - the Google Sheet tab "Local - St Charles and St Louis", columns L and M
6. Commit and push after the group of posts. Do not change docs/pricing.md.
7. If a group rejects the post, says "admin approval", or asks for a fee: stop on that group, write the reason in `Notes`, and go on to the next time slot.

Rules that do not change

- No price in a post. Send the price list in a message when someone asks.
- Business name, phone and town in every post. O'Fallon and St Louis Small Business require it.
- One post per group per 30 days. Wentzville: Monday, Wednesday or Friday only.
- Warrenton gets this one post, then stop.
- St. Peters and Lake St Louis Neighbors: no ads. Answer questions there only.
- Do not post in the 4 groups that are still waiting for approval.
