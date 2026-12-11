#!/usr/bin/env python3
"""Ring a reminder for each Facebook post in tracker/post-plan-today.csv.

Use:
  python3 tools/post_timer.py            wait for each time, then show the post
  python3 tools/post_timer.py --list     show all posts now, no waiting
  python3 tools/post_timer.py --start 3  start at post 3
  python3 tools/post_timer.py --fast     wait 10 seconds between posts (test)

Times in the file are Central Time. The script uses the local clock of the
machine it runs on, so run it where the clock is set to Central Time.
"""
import csv
import datetime as dt
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = os.path.join(HERE, "..", "tracker", "post-plan-today.csv")
BAR = "=" * 68
CT = dt.timezone(dt.timedelta(hours=-6))  # Central Standard Time


def target_ct(hh, mm):
    """Today at hh:mm Central Time, as a real datetime."""
    today = dt.datetime.now(dt.timezone.utc).astimezone(CT).date()
    return dt.datetime.combine(today, dt.time(hh, mm), tzinfo=CT)


def load():
    with open(PLAN, newline="", encoding="utf-8") as fh:
        return [r for r in csv.DictReader(fh) if r.get("Group")]


def bell(times=3):
    for _ in range(times):
        sys.stdout.write("\a")
        sys.stdout.flush()
        time.sleep(0.25)


def notify(title, body):
    """Best-effort desktop notification. Safe when the tool is missing."""
    try:
        if sys.platform == "darwin":
            os.system(
                "osascript -e 'display notification %r with title %r'"
                % (body, title)
            )
        elif sys.platform.startswith("linux"):
            os.system("notify-send %r %r 2>/dev/null" % (title, body))
        elif sys.platform.startswith("win"):
            os.system(
                'powershell -c "[console]::beep(880,300);" 2>NUL'
            )
    except Exception:
        pass


def show(row, num, total):
    bell()
    notify("Post %d of %d: %s" % (num, total, row["Group"]), "Time to post")
    print("\n" + BAR)
    print("POST %d of %d   %s CT   %s" % (num, total, row["Time (CT)"], row["Group"]))
    print(BAR)
    print("Limit: " + row["Limit"])
    print("Open:  " + row["Link"])
    print("\n--- copy from here ---\n")
    print(row["Post text"])
    print("\n--- stop copy ---")
    if row.get("Next post"):
        print("\nAfter it is live: Last post = today, Next post = " + row["Next post"])
    else:
        print("\nAfter it is live: Last post = today. This group gets one post only.")
    print(BAR)


def main():
    args = sys.argv[1:]
    rows = load()

    if not rows:
        print("No rows in " + PLAN)
        return 1

    if "--list" in args:
        for i, row in enumerate(rows, 1):
            show(row, i, len(rows))
        return 0

    start = 1
    if "--start" in args:
        start = max(1, int(args[args.index("--start") + 1]))

    fast = "--fast" in args
    print("%d posts planned. Ctrl+C stops the timer." % len(rows))
    print("Keep this window open. Leave it running.\n")

    for i, row in enumerate(rows, 1):
        if i < start:
            continue
        if fast:
            wait = 10
        else:
            hh, mm = (int(x) for x in row["Time (CT)"].split(":"))
            wait = (target_ct(hh, mm) - dt.datetime.now(dt.timezone.utc)).total_seconds()
        if wait > 0:
            print("Next: %s at %s CT (in %d min)." % (row["Group"], row["Time (CT)"], round(wait / 60)))
            time.sleep(wait)
        else:
            print("Late for %s CT. Showing it now." % row["Time (CT)"])
        show(row, i, len(rows))
        input("Press Enter when the post is live (or to skip). ")

    print("\nAll posts done. Set Last post and Next post in the tracker.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
