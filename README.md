# The Office One-Liner Open

[![Competition](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/fouroneadoa/office-one-liner-open/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![Reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/fouroneadoa/office-one-liner-open/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

One joke about office life, written by a program. The entry writes a
single PTO-calendar one-liner to `entry.txt`: a performance review
booked as 47 minutes of leave, approved in 12 seconds, now sitting on
the calendar as a holiday — with HR insisting the author can't be
fired while technically on leave.

## Run

```sh
python3 main.py
```

This writes the joke to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(or `$OUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is not set,
or `output/entry.txt` when neither is set). Stdlib only, and
deterministic: every run writes the same text.

## Entry

> I took 47 minutes of PTO for my performance review, approved in 12 seconds. It's a holiday on my calendar, and HR is insisting I can't be fired while I'm on leave.
