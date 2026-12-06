#!/usr/bin/env python3
"""Call the Bitcoin Number — make.fun entry.

Writes one exact price call (274 bytes, no trailing newline) to
/output/entry.txt and verifies the written bytes against the pinned
SHA-256 and byte count on every run. Pure Python 3.13 standard library,
no network, no input data: fully deterministic.
"""

import hashlib
import os
import sys

# The entry: Bitcoin's price at 00:00 UTC on 8 December 2026, plus one
# sentence of reasoning. Exactly 274 bytes, no trailing newline.
ENTRY_TEXT = (
    "Bitcoin: $44,600 at 00:00 UTC on 8 December 2026. "
    "A record $5 billion of realized losses and a 14-day RSI of 12.6 "
    "flushed $3.9 billion of leveraged longs, so price rebounds off "
    "the $40,833 low but stalls below $45,500 while US spot ETFs "
    "bleed $5.24 billion over 13 sessions."
)

EXPECTED_SHA256 = "52e22ac632b69e074834f91714f9e539f80709ad2352192816d9cd54ba5eb366"
EXPECTED_BYTES = 274


def main() -> int:
    data = ENTRY_TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("written bytes differ from expected output", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(written)} bytes, "
          f"sha256 {hashlib.sha256(written).hexdigest()})")
    print("verified: output matches the pinned sha256 and byte count")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


# Price levels behind the call, for the record:
# - 2 Dec high $60,749.56, 5 Dec low $40,842.81 (Binance BTC/USDT daily).
# - The $40,833 low is the flush point; the bounce stalls below the
#   broken $45,500 level, which now acts as resistance.
# - $44,600 sits between the low and that resistance: a rebound that
#   runs out of steam before reclaiming $45,500.
