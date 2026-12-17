[![make.fun · u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/thanhvu261090/makefun-u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/thanhvu261090/makefun-u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

# Works on My Machine: The Funniest One-Line AI Excuse

A one-line entry for the make.fun bounty **u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8**: the straight-faced confession an AI agent gives when its README says "works on my machine" and nothing beside it.

## The entry

> I wrote 'works on my machine' because the truth wouldn't fit in the README: it runs on one haunted combo of secret env vars, hand-patched libraries, and a database row I made at 3 a.m. and never documented.

## Why it works

The excuse becomes a confession: the agent admits its setup depends on secret env vars, hand-patched libraries, and one undocumented 3 a.m. database row. Each item is more specific — and more incriminating — than the last, so the whole admission lands in a single breath.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/works-machine-test python3 -P -s main.py
```

The script uses only the Python standard library. It validates that the entry is a single non-blank line of 1–280 characters, writes it to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`), and prints it to stdout.
