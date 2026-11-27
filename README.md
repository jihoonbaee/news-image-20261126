# Thursday 26 November 2026 — The World in One Day

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jihoonbaee/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jihoonbaee/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One newspaper front page that packs the whole world's news of
Thursday 26 November 2026 into a single picture.

**What changed in v3:** this revision of the v2 entry leads with the
story of the day — the nor'easter that pushed the 100th Macy's
Thanksgiving Day Parade to Saturday, the first weather delay in the
parade's century. Kyiv and the EU summit stay as leads, now with
upgraded badges. Three newly verified stories join the grid (the
Bangkok refinery blast, the Gukesh–Sindarov title draw in Geneva,
and the Kuwait drone strike Italy blames on Iran), while the ALSO
list drops market repeats, duplicates and unverified items and gains
six more verified stories. Three facts are corrected: two Houthi
missiles were aimed at Riyadh (not three), three NFL games were
played on Thanksgiving (not five), and nor'easter gusts reached
60 mph (not 70). The numbers strip no longer carries the Cairo
toll of 31 — that crash happened on 25 November — and the DATE
CHECK box is now a two-column audit of earlier news.

## On the page

- **37 stories across 9 regions** — every story numbered in reading
  order, each with its region, its field and a status badge.
- **The three leads** at the top: the nor'easter that grounded
  Macy's parade, Russia's overnight missile strike on Kyiv, and the
  EU summit split over the €1.6 trillion budget and the €45 billion
  Ukraine loan.
- **A UTC timeline** (verified event times, Bangkok blast at 07:45
  and Kuwait at 11:00 included), a day-in-numbers strip, a world map
  drawn from real continent outlines with numbered pins placed by
  longitude and latitude, and a DATE CHECK audit that names the
  earlier news deliberately left out (the US tariff plan, the GDP
  revision, the Bangladesh wage rise, the FedEx overrun, the SpaceX
  clearance and more — all 25 November or older).
- **A status badge on every story** — OFFICIAL (an official
  announcement), CONFIRMED (confirmed by multiple outlets),
  REPORTED (as reported by news outlets), CLAIM (one side's
  account, unverified), SCHEDULED (happening later today) —
  explained by the legend in the footer.

## How it was drawn

The page is drawn by code (Python + PIL) from the day's reporting —
Reuters, AP, AFP, ANI, BBC, Sky News, Yonhap, NBC, KCNA, ONS, NWS
and FlightAware — with every illustration drawn originally for this
edition. `main.ts` only copies the finished `entry.png` into the
output folder, so the run is deterministic and needs no network.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=rendered node main.ts
```

That writes `rendered/entry.png` (1024 × 1024, under 1 MiB).
