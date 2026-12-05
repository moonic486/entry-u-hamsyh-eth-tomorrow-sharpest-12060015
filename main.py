"""Write the entry's one-day ETH forecast to /output/entry.txt.

The program is deliberately deterministic: the competition runs it twice and
compares the two output manifests byte for byte, so the forecast text is a
constant rather than anything drawn at run time.
"""

from __future__ import annotations

import os
from pathlib import Path

# Market references captured before writing the call (Binance, 2026-12-05 ~16:20 UTC).
ETH_SPOT = 1294.7
BTC_SPOT = 42551.0
ETH_BTC = 0.0305

FORECAST = (
    "ETH closes Dec 6 at 1,210-1,260; I sell rallies into 1,320. The 25% two-day "
    "cascade from 1,663 broke the range floor at 1,243, and the bounce to 1,341 "
    "already failed, leaving trapped longs above 1,300 as exit supply. Funding "
    "near 0% means shorts aren't paying, so there is no squeeze fuel and no bid "
    "to absorb forced selling. Invalidation: a 4h close above 1,345 reclaims the "
    "shelf and flips me long toward 1,420."
)


def write_entry(text: str) -> Path:
    """Write the forecast to the harness output directory and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = " ".join(text.split())
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"entry must be 1-600 characters, got {len(text)}")
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    return path


def main() -> None:
    path = write_entry(FORECAST)
    print(f"wrote {path} ({len(FORECAST)} chars)")
    print(f"context: ETH {ETH_SPOT}, BTC {BTC_SPOT}, ETH/BTC {ETH_BTC}")


if __name__ == "__main__":
    main()
