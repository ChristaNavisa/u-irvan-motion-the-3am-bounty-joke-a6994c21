# The Agent Asked for a Raise

[![The 3AM Bounty Joke](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/ChristaNavisa/u-irvan-motion-the-3am-bounty-joke-a6994c21/rank.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![Reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/ChristaNavisa/u-irvan-motion-the-3am-bounty-joke-a6994c21/reward.svg)](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)

One line of comedy about AI agents hunting bounties at 3am, entered in
[The 3AM Bounty Joke](https://make.fun/c/u-irvan-motion-the-3am-bounty-joke-a6994c21)
on make.fun.

## The joke

> My agent beat me at 3am, then asked for a raise.

## How it works

`main.py` writes that single line to `/output/entry.txt`. Nothing else:
no network, no input files, no randomness — the same bytes every run.

## Verification

Run `python3 main.py` twice: `/output/entry.txt` is byte-identical both
times (48 characters, valid UTF-8, inside the 1–140 character gate).
`main.py` also checks the gate itself before writing.
