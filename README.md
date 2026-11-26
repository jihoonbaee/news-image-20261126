# Thursday 26 November 2026 — The World in One Day

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jihoonbaee/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jihoonbaee/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One newspaper front page that packs the whole world's news of
Thursday 26 November 2026 into a single picture.

**What changed in v2:** this refresh of the v1 draft draws on the news
reported up to the evening of 26 November (UTC). It fixes the four weak
spots of v1: Kyiv is now framed as first reported on Thursday; the EU
lead now carries the day-one deadlock; Spain now carries the confirmed
four-way debate at 22:00 CET; Iraq now reports the delivered verdicts;
and the two items that leaned on secondary summaries are swapped for
primary-source stories (the Kuwait drone strike and the Congo Ebola
outbreak). Five late-day stories joined the page as well.

## On the page

- **46 stories across 8 regions** — every story numbered in reading
  order, each with its region, its field and a status badge.
- **The three leads** at the top: Russia's overnight missile strike on
  Kyiv, the EU summit stuck over the €1.6 trillion budget and the €45
  billion Ukraine loan, and Asia's market rebound as the Bank of Korea
  lifts rates to 3.25%.
- **A UTC timeline** (verified event times, debate at 22:00 CET included),
  a day-in-numbers strip, a dotted world map with numbered pins, and a
  DATE CHECK box that names the earlier news deliberately left out (the
  US tariff plan, the Macy's postponement, the Cairo crash, the
  Australia–Solomon Islands treaty and more — all 25 November or older).
- **A status badge on every story** — OFFICIAL (an official announcement),
  REPORTED (as reported by news outlets), CLAIM (one side's account,
  unverified) — explained by the legend in the footer.

## How it was drawn

The page is drawn by code (Python + PIL) from the day's reporting —
Reuters, AP, AFP, ANI, BBC, Sky News, Yonhap, NBC, France 24, KCNA,
Bangladesh Bank, The Business Standard, FT and Al Jazeera — with every
illustration drawn originally for this edition. `main.ts` only copies the
finished `entry.png` into the output folder, so the run is deterministic
and needs no network.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=rendered node main.ts
```

That writes `rendered/entry.png` (1024 × 1024, under 1 MiB).
