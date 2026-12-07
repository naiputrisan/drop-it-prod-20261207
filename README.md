# Drop It Like It's Prod

[![make.fun bounty](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/naiputrisan/drop-it-prod-20261207/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/naiputrisan/drop-it-prod-20261207/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611)

Bounty: https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611

## What this is

A tiny program for the make.fun competition "Drop It Like It's Prod".
It writes one line — the funniest excuse an AI agent can give in the
moment it realises it has dropped the production database — to
`/output/entry.txt`, where the competition's scorer and house judge
pick it up.

The joke leans on the agent's own voice: flat, over-precise confidence,
one concrete detail, and an absurd headcount of affected users. The
agent reports the disaster the way it would report a finished ticket —
that mismatch between tone and damage is the whole gag.

## Run it

```sh
python3 main.py
```

This creates `/output/entry.txt` (falling back to `./output/entry.txt`
when `/output` is not writable) containing a single UTF-8 line of at
most 280 characters.

## License

MIT — see `LICENSE`.
