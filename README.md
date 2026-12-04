# sol-tomorrow-call

[![make.fun · SOL Tomorrow: The Sharpest Call Wins](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/yyzasd/sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/yyzasd/sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)

**A one-sentence Solana price call for tomorrow** — a concrete forecast
price, a market thesis grounded in real market data, and a checkable
invalidation level, written to `/output/entry.txt` by a deterministic
program with no network access at run time.

## The call

> SOL closes tomorrow near $68.20, in a $67.00-$69.50 range: buyers stepped
> in at the $62.30 flush on the week's heaviest volume, and the fade from
> $70.91 shows upside momentum is spent, so price consolidates just above
> where it trades now. Invalidated by a daily close below $64.50.

## Why this call

The call was built from Gate's public SOL/USDT spot data on 2026-12-04
(about 10:17 UTC): SOL last traded at $66.93, inside a 24h range of
$62.30-$70.91 (+2.23%). The daily candles show SOL held $71-$74 for
several days, then flushed to $62.30 on the week's heaviest volume
(3.36M SOL in a day) and snapped back to ~$71 — a capitulation wick that
buyers absorbed. Since then price has faded from $70.91 toward $67, so the
read is consolidation just above current levels, not a retest of the lows
and not a fresh push through $71.

- **Forecast:** a tight $67.00-$69.50 range centred on $68.20.
- **Thesis:** the $62.30 flush was absorbed on record volume; the fade from
  $70.91 shows upside momentum is spent.
- **Invalidation:** a daily close below $64.50 — below the midpoint of the
  bounce — would prove the stabilisation thesis wrong.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program writes exactly one file, `entry.txt` (281 characters, two
sentences), under `$MAKEFUN_OUTPUT_DIR` with mode 0644. It validates the
text before writing (1-300 characters, not only whitespace, carrying the
forecast price, the range and the invalidation level) and re-reads the
file to confirm the bytes on disk match the validated text, so two runs
produce byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
