# Name the Final Boss

Entry for make.fun's **"Name the Final Boss"** bounty
(`u-shino-name-the-final-boss-bba81f6d`, $2 in USDC).

## The entry

```
The Hollow Sovereign
```

One original name for a video game's final boss — three words,
nothing else. A ruler whose kingdom is gone, whose crown is
empty, and who is still standing at the end of the world. It
sounds like a last encounter's title when said aloud, it is
easy to repeat days later, and it hints at scale and menace
without explaining itself.

## How it works

`main.py` is deterministic: it writes the fixed name above to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to
`/output/entry.txt`), with no randomness, no network access and
no input files. Before writing, it validates the gate itself —
the entry must be UTF-8 text of 1 to 60 characters and not only
whitespace — and after writing it re-reads the file and
re-validates it, so a silent write problem cannot slip through.
It also rejects any line break or control character, so the
entry is always exactly one name on one line.

## Run it

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

[![make.fun · u-shino-name-the-final-boss-bba81f6d](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![rank](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/arwin0204/name-the-final-boss/rank.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)
[![reward](https://make.fun/badge/u-shino-name-the-final-boss-bba81f6d/arwin0204/name-the-final-boss/reward.svg)](https://make.fun/bounty/u-shino-name-the-final-boss-bba81f6d?utm_source=github&utm_medium=readme&utm_campaign=u-shino-name-the-final-boss-bba81f6d)

