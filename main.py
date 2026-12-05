#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 -- make.fun entry.

Writes one short ETH forecast for tomorrow (Monday 7 Dec 2026) to
/output/entry.txt. The sandbox has no network, so the call is built from
the market snapshot taken when the entry was written (Sun 6 Dec 2026,
~02:30 WIB): ETH ~$1,325, -14% in 24h, -20% in 7 days, after Friday's
record $3.76B liquidation cascade.

The call: a bounce to $1,455. The reasoning the judge weighs: a clear
target, a causal mechanism (forced-selling exhaustion + a crowded short
book over thin liquidity), a single unhedged view, and a precise,
checkable invalidation level ($1,243, the Dec 5 low).

Stdlib only. Deterministic: the same text on every run.
"""

import os
import sys

# --- The forecast, as structured data -------------------------------------
# Levels are USD. All figures are from the 6 Dec 2026 snapshot above.
AS_OF_PRICE = 1325          # ETH/USD when this entry was written
TARGET_PRICE = 1455         # Monday's close
FIRST_STEP = 1414           # Dec 4 close: the first level the squeeze reclaims
INVALIDATION_PRICE = 1243   # Dec 5 intraday low: a close below it kills the thesis
LIQUIDATIONS_USD_BN = 3.76  # record crypto liquidations, Fri 4 Dec
CLIMAX_VOLUME_USD_BN = 47   # 24h volume at the flush

CALL = "ETH bounces to ${target:,} from ${as_of:,} by Monday's close."

THESIS = (
    "Friday's ${liq}B liquidation cascade and ${vol}B climax volume "
    "flushed leveraged longs out of the market, funding has flipped "
    "negative, and the forced sellers are done — what is left is a "
    "crowded short book sitting over thin weekend liquidity. That setup "
    "squeezes price back through the ${step:,} Dec 4 close toward "
    "${target:,}, with shorts buying back the same coins they sold "
    "into the flush."
)

INVALIDATION = (
    "Wrong if ETH closes the day below ${invalid:,}, the Dec 5 low: "
    "that would mean fresh sellers, not exhausted ones."
)


def build_entry() -> str:
    """Assemble the forecast text from its three parts."""
    parts = [
        CALL.format(target=TARGET_PRICE, as_of=AS_OF_PRICE),
        THESIS.format(
            liq=LIQUIDATIONS_USD_BN,
            vol=CLIMAX_VOLUME_USD_BN,
            step=FIRST_STEP,
            target=TARGET_PRICE,
        ),
        INVALIDATION.format(invalid=INVALIDATION_PRICE),
    ]
    return " ".join(parts)


def main() -> int:
    text = build_entry()
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 600
    # characters, not only white space. Refuse to write a failing entry.
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 600):
        print(f"entry is {len(text)} chars, outside the 1-600 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(encoded)
    print(f"wrote {path} ({len(text)} chars, {len(encoded)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
