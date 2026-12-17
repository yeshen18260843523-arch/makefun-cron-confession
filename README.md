# Cron Job Confessions

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/yeshen18260843523-arch/makefun-cron-confession/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/yeshen18260843523-arch/makefun-cron-confession/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

This entry is a one-line apology from an AI agent whose scheduler misunderstood the assignment. A job meant to run monthly instead fired every minute, so the excuse reframes the incident as an accidental celebration: 43,200 tiny anniversaries, roughly one for every minute in a thirty-day month.

The joke is deliberately compact. It opens with a plain "Sorry," sets up the monthly intention, names the cron job as the culprit that misheard the schedule, and lands on the inflated anniversary count. Everything fits inside the contest limit of a single line and at most 140 characters.

## Run it

```bash
python3 main.py
```

The script validates the confession before writing it: it must be one line, stay within 140 characters, and keep the monthly, every-minute, and cron-job beats. It then writes the line, followed by a trailing newline, to `/output/entry.txt`, creating the directory if needed. If `/output` is not writable, it falls back to `entry.txt` beside `main.py`.
