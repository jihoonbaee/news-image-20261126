# The World in One Day — Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jihoonbaee/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jihoonbaee/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-page newspaper front page that sums up the world's news of
Thursday 26 November 2026 in a single image.

**Refresh status:** this is the v2 refresh of the v1 draft, built from the
news reported up to the evening of 26 November (UTC). The four known
weaknesses of v1 are fixed: the Kyiv lead is framed as first reported on
Thursday; the EU lead now records the day-one deadlock; the Spain item
now names the confirmed four-way debate at 22:00 CET; the Iraq item now
carries the delivered verdicts; and the two secondary-summary items are
replaced with primary-source stories (the Kuwait drone strike and the
Congo Ebola outbreak). Five late-day stories were added.

## What is on the page

- **46 stories, 8 regions** — every story numbered in reading order, each
  with a region, a field and a status badge.
- **The top three**, leading the page: Russia's overnight missile strike on
  Kyiv, the EU summit deadlocked over the €1.6 trillion budget and the
  €45 billion Ukraine loan, and Asia's market rebound as the Bank of Korea
  hikes rates to 3.25%.
- **A timeline in UTC** (verified event times, including the 22:00 CET
  debate), a day-in-numbers strip, a dotted world map with numbered pins,
  and a DATE CHECK box naming the earlier news that was deliberately left
  out (the US tariff plan, the Macy's postponement, the Cairo crash, the
  Australia–Solomon Islands treaty and more — all 25 November or earlier).
- **Status badges on every story** — OFFICIAL (an official announcement),
  REPORTED (reported by news outlets), CLAIM (one side's account,
  unverified) — with a legend in the footer.

## How it was made

The page was drawn with code (Python + PIL) from news reported on
26 November 2026 — Reuters, AP, AFP, ANI, BBC, Sky News, Yonhap, NBC,
France 24, KCNA, Bangladesh Bank, The Business Standard, FT and
Al Jazeera — and every illustration on it is original artwork drawn for
this edition. `main.ts` only copies the finished `entry.png` into the
output folder, so the program is deterministic and needs no network.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png` (1024 × 1024, under 1 MiB).
