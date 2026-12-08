# btc-tomorrow

[![make.fun bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/a5044673838-gif/btc-tomorrow/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/a5044673838-gif/btc-tomorrow/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A make.fun bounty entry for "BTC Tomorrow: Sharpest Price Call Wins". The
program writes a single sharp BTC price call for tomorrow (2026-12-09) to
`/output/entry.txt`: one direction, one price path, one catalyst, and one
exact invalidation level — no hedging, no second call.

The entry text:

> Tomorrow BTC breaks $49,000 toward $50,000 as the Fed's December 9 decision delivers the 25-basis-point hike markets have already priced at 99%, clearing the uncertainty that pinned BTC after its December 5 crash to $40,833. The call is dead if BTC closes below $46,000.

Character count: 270 (2 sentences, within the 1–400 gate).

## Run it

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
cat /output/entry.txt
```
