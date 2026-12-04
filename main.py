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

# Market levels as of 4 December 2026, ~09:20 UTC (see docstring above).
FLUSH_LOW = 50_855      # 3 Dec capitulation low after the quantum warning
BOUNCE_HIGH = 54_574    # overnight relief-bounce high
BREAKDOWN_TARGET = 48_000  # opens if the flush low gives way
TARGET_HOUR = "21:00 WIB, 5 December"

# The call is derived, not hard-coded: the midpoint of the flush low and
# the bounce high, rounded half-up to a whole dollar.
# (50,855 + 54,574 + 1) // 2 = 52,715  (integer arithmetic, no float error)
CALL = (FLUSH_LOW + BOUNCE_HIGH + 1) // 2
assert CALL == 52_715, f"midpoint derivation drifted: {CALL}"


def build_entry() -> str:
    """Assemble the forecast text from the derived constants."""
    return (
        f"Bitcoin: ${CALL:,} at {TARGET_HOUR}. The Dec 3 flush to "
        f"${FLUSH_LOW:,} on $2.6B liquidations was forced selling after the "
        f"quantum warning; the bounce hit ${BOUNCE_HIGH:,}. Price settles "
        f"at their midpoint: (${FLUSH_LOW:,}+${BOUNCE_HIGH:,})/2 = ${CALL:,}. "
        f"Under ${FLUSH_LOW:,} kills it; ${BREAKDOWN_TARGET:,} opens."
    )


MAX_CHARS = 280


def validate(text: str) -> None:
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, must be 1-280"
    assert text.strip(), "entry must not be only whitespace"
    # Self-check: the text must actually carry the derived call and the
    # midpoint expression it claims, so a derivation drift fails loudly
    # instead of silently shipping a stale hard-coded number.
    assert f"${CALL:,}" in text, "entry text does not contain the derived call"
    assert (
        f"(${FLUSH_LOW:,}+${BOUNCE_HIGH:,})/2 = ${CALL:,}" in text
    ), "entry text does not show the midpoint derivation"
    text.encode("utf-8")


def main() -> None:
    entry = build_entry()
    validate(entry)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
