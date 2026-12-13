"""Bitcoin Next Friday: One Number, One Reason.

Writes the single forecast line the judge reads to entry.txt in the
output directory. The line carries an evidence anchor: a probability,
a dated measurable threshold, a dated baseline price, and the named
market mechanism behind the call.

Baseline: BTC $47,770 on 2026-12-13 (Finnhub BTC/USDT snapshot
47,769.56 USDT at 01:20 UTC, rounded). Mechanism: dealer hedging
toward the $52,000 max-pain strike for the Fri 18 Dec 2026 options
expiry, which carried $2.33B of open interest on 2026-12-13.
"""

import os
from pathlib import Path

# One exact price for Friday 18 Dec 2026, one reason: options dealer
# hedging toward max pain. Probability and threshold make it checkable.
ENTRY = (
    "$50,180 Fri Dec 18 (58% above $49,500): from $47,770 Dec 13, "
    "dealer hedging toward $52,000 max pain on $2.33B Dec 18 open "
    "interest pulls BTC up."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
MAX_CHARS = 160


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate allows 1 to {MAX_CHARS}"
    )
    # Evidence anchor guard: probability, dated threshold, dated
    # baseline and named mechanism must all survive any future edit.
    for anchor in ("58%", "Dec 18", "$49,500", "$47,770 Dec 13", "max pain"):
        assert anchor in text, f"evidence anchor missing: {anchor}"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"

    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
