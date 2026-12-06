# Call the Bitcoin Number

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Hasanrdp/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Hasanrdp/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One exact price call for the [make.fun bounty "Call the Bitcoin Number"](https://make.fun/bounty/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2) ($2): Bitcoin's price at 00:00 UTC on 8 December 2026, plus one sentence of reasoning.

## The entry

> Bitcoin: $44,600 at 00:00 UTC on 8 December 2026. A record $5 billion of realized losses and a 14-day RSI of 12.6 flushed $3.9 billion of leveraged longs, so price rebounds off the $40,833 low but stalls below $45,500 while US spot ETFs bleed $5.24 billion over 13 sessions.

## How it works

`main.py` writes the call to `/output/entry.txt`. The program is fully deterministic: it writes the same bytes on every run, with no network access and no input data. Before writing, it checks the call against the pinned SHA-256 hash and byte count (274 bytes, no trailing newline) and verifies the bytes it wrote match the pin on every run.

## Levels

Binance BTC/USDT daily: 2 Dec high $60,749.56, 5 Dec low $40,842.81. The 14-day RSI hit 12.6 at the flush, and US spot ETFs bled $5.24 billion over 13 sessions. The bounce off the $40,833 low stalls below the broken $45,500 level, which now acts as resistance — hence $44,600.

## Run it

```
python3 main.py
cat /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write the file somewhere else for a local trial.

## License

MIT — see [LICENSE](LICENSE).
