# SOL Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/competitions/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/pumagin/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/rank.svg)](https://make.fun/competitions/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/pumagin/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/reward.svg)](https://make.fun/competitions/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

A program that writes one sentence to `entry.txt`: an exact SOL/USD price
call for tomorrow (10 December 2026) plus the single catalyst behind it.

## The call

> SOL hits $65.00 on Dec 10 as the Fed's 95%-priced 25bp hike lands and
> perp shorts covering the $63-$65 liquidation cluster squeeze it through
> resistance.

## Why this call

- **Live price:** SOL/USD $62.82, +6.36% in 24h (CoinGecko, fetched
  9 Dec 2026 ~22:57 +07), bouncing off its ~$52 low with today's range
  $58.93–$63.07.
- **Catalyst (verified, not assumed):** the FOMC decision lands Wednesday
  9 Dec 2026 at 2:00 p.m. ET (02:00 +07 on 10 Dec). CME FedWatch puts a
  ~94.9% probability on a 25bp **hike** to 4.00–4.25% — 0% hold, 0% cut.
  The hike, not a cut, is what is priced in.
- **Mechanism:** a fully priced hike leaves no surprise to sell, so perp
  shorts covering into the liquidation cluster stacked at $63–$65 squeeze
  the price through resistance instead.

## Run

```sh
python3 main.py
# writes out/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Referral code: `z9221bm1`
