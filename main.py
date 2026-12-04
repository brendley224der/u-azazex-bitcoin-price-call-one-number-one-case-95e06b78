"""Bitcoin price forecast for 21:00 WIB (14:00 UTC) on 5 December 2026.

Writes one short forecast text to /output/entry.txt (pure Python stdlib,
deterministic: the same text on every run).

The forecast: Bitcoin trades at $52,715 at 21:00 WIB on 5 December 2026.

Reasoning (grounded in the market as of 4 December 2026, ~09:20 UTC):
- On 3 December BTC flushed from a $58,935 close (2 December) to a $50,855
  low on about $2.6B of liquidations after the US quantum-encryption warning.
  That is forced selling, not a fundamental break in demand.
- The relief bounce reached $54,574 overnight, then faded; the market is
  settling between the flush low and the bounce high.
- The midpoint of those two levels is ($50,855 + $54,574) / 2 = $52,714.50,
  rounded to the definite call of $52,715.
- The call is wrong if BTC breaks below $50,855, the capitulation low;
  then $48,000 opens up.
"""

import os

ENTRY = (
    "Bitcoin: $52,715 at 21:00 WIB, 5 December. The Dec 3 flush to $50,855 on "
    "$2.6B liquidations was forced selling after the quantum warning; the bounce "
    "hit $54,574. Price settles at their midpoint: ($50,855+$54,574)/2 = $52,715. "
    "Under $50,855 kills it; $48,000 opens."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
