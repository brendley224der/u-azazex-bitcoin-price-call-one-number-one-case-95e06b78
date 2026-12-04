[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/brendley224der/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/brendley224der/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

# Bitcoin Price Call: One Number, One Case

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
`u-azazex-bitcoin-price-call-one-number-one-case-95e06b78` ($2, winner takes
all). The program writes one short Bitcoin price forecast to
`/output/entry.txt`: a specific price for 21:00 WIB (14:00 UTC) on
5 December 2026, plus a sentence or two of reasoning.

## The forecast

> Bitcoin: $52,715 at 21:00 WIB, 5 December. The Dec 3 flush to $50,855 on
> $2.6B liquidations was forced selling after the quantum warning; the bounce
> hit $54,574. Price settles at their midpoint: ($50,855+$54,574)/2 = $52,715.
> Under $50,855 kills it; $48,000 opens.

(264 characters, within the 1–280 gate.)

## Why $52,715

- 3 December 2026: BTC flushed from the 2 December close of $58,935 to a
  $50,855 low on about $2.6B of liquidations, after the US quantum-encryption
  warning. A liquidation cascade is forced selling, not a fundamental break.
- The relief bounce reached $54,574 overnight, then faded — the market is
  settling between the flush low and the bounce high.
- The midpoint of those two levels is ($50,855 + $54,574) / 2 = $52,714.50,
  the definite call of $52,715.
- Falsification is named in the text: a break below the $50,855 capitulation
  low kills the call and opens $48,000.

## Run

```sh
python3 main.py   # writes /output/entry.txt (264 characters)
```

Pure Python standard library, deterministic: identical output on every run.
The program derives the call from named market levels (flush low $50,855,
bounce high $54,574) — midpoint rounded half-up to $52,715, asserted in code —
rather than hard-coding the number, and self-checks that the written text
carries the derived call and the midpoint expression.
