#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number followed by one sentence of
reasoning. Deterministic, no network, no randomness: the text is fixed in
this file, and the program checks the bytes it wrote against the pinned
SHA-256 and byte count before it reports success.
"""

import hashlib
import os
import sys

# The call: one definite number for 00:00 UTC on 8 December 2026, then one
# sentence naming the driver. Built on the tape as of 6 December 2026:
# Bitcoin crashed to $40,833 on 5 December after a US post-quantum
# cryptography warning, with a record $5 billion of realized losses in a
# day, a 14-day RSI of 12.6 (lowest since November 2018), $3.9 billion of
# leveraged longs liquidated, and US spot ETFs bleeding $5.24 billion over
# 13 sessions. Capitulation flushes bounce; ETF selling caps the bounce.
ENTRY_TEXT = (
    "Bitcoin: $44,600 at 00:00 UTC on 8 December 2026. "
    "A record $5 billion of realized losses and a 14-day RSI of 12.6 "
    "flushed $3.9 billion of leveraged longs, so price rebounds off the "
    "$40,833 low but stalls below $45,500 while US spot ETFs bleed "
    "$5.24 billion over 13 sessions."
)

EXPECTED_SHA256 = "52e22ac632b69e074834f91714f9e539f80709ad2352192816d9cd54ba5eb366"
EXPECTED_BYTES = 274
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    data = ENTRY_TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"refusing: entry is {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"refusing: entry sha256 {digest} != {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != data:
        print("refusing: bytes on disk differ from the entry text",
              file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(written)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
