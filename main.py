#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — entry program.

Writes one short ETH forecast for tomorrow to /output/entry.txt:
a price call, a thesis, and a checkable invalidation level.

The forecast is embedded in the program (the grading sandbox has no
network), anchored on ETH $1,292.14 / BTC $42,889 as observed on
5 Dec 2026 ~23:45 WIB via CoinGecko.
"""

import os

ENTRY = (
    "Call: ETH trades at $1,310 tomorrow. "
    "Thesis: BTC is steady near $42,900, so ETH's repeated holds above "
    "$1,290 support show dip-buyers absorbing supply; a reclaim of the "
    "$1,300 round number then forces short-covering that carries ETH about "
    "1.4% higher, with spot buying leading rather than leveraged longs. "
    "Invalidation: a 4-hour close below $1,285 breaks the higher-low "
    "structure and flips the call to $1,240."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    text = ENTRY.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} out of range 1-600")
    if not text.strip():
        raise SystemExit("entry is blank")

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)

    # Verify what was written is exactly what was validated.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("verification failed: written text differs")
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
