# Call the Bitcoin number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Hasanrdp/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Hasanrdp/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

Entry for the [Call the Bitcoin number](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2) bounty on make.fun.

## What it does

`main.py` writes one Bitcoin price call to `/output/entry.txt`: a definite
price number for 00:00 UTC on 8 December 2026, followed by one sentence of
reasoning. The call is fixed in the program, so both runs write the same
bytes — deterministic, no network, no randomness.

The call: **Bitcoin $44,600 at 00:00 UTC on 8 December 2026.** After a
record $5 billion of realized losses and a 14-day RSI of 12.6 flushed
$3.9 billion of leveraged longs, price rebounds off the $40,833 low but
stalls below $45,500 while US spot ETFs bleed $5.24 billion over
13 sessions.

## Run it

```sh
python3 main.py
```

It verifies the entry text against its pinned SHA-256 and byte count
(274 bytes) before writing, then confirms the bytes on disk match.

## License

MIT — see [LICENSE](LICENSE).
