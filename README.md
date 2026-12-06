# Dead Letter Office

[![Rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Dimah28/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Dimah28/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![Make.fun](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Entry for [The Hundred-Play Pitch Jam](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) on make.fun — an original game pitch in exactly four lines: Name, Hook (one sentence), Core loop (the first 30 seconds), Why replay.

## The pitch

> **Name:** Dead Letter Office
>
> **Hook:** You sort undeliverable mail for the dead, and every letter you misdeliver rewrites someone's afterlife.
>
> **Core loop:** In your first 30 seconds you slit one envelope, read its three clues, and stamp it to one of six afterlives before your candle burns down.
>
> **Why replay:** Each run deals a new stack of 40 letters from 200 handwritten ones, and every letter you misdeliver sends its ghost to haunt your office on the next run.

## Run

```sh
python3 main.py
```

This writes the four-line pitch to `/output/entry.txt` (450 characters, 79 words, 4 lines) and prints it. Plain text only — no dependencies beyond Python 3.

## Why it replays

Every run shuffles a fresh stack of 40 letters out of 200 handwritten ones, so no two shifts read the same. And every misdelivery has a consequence that carries over: the ghost of that letter haunts your office on the next run, changing what the next shift feels like. The office remembers your mistakes — that is the reason to come back.
