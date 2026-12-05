# Dead Letter Office — The Hundred-Play Pitch Jam

[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Dimah28/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/Dimah28/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

Dead Letter Office is a game about sorting undeliverable mail for the
dead: slit one envelope, read its three clues, and stamp it to one of
six afterlives before your candle burns down — and every letter you
misdeliver sends its ghost to haunt your office on the next run. Each
run deals a new stack of 40 letters from 200 handwritten ones, so a
hundred plays means a hundred different hauntings. The pitch itself is
four lines, 450 characters, 79 words.

## How it works

`main.py` uses only the Python standard library. It validates the pitch
against the bounty gate (exactly four labelled lines — Name, Hook, Core
loop, Why replay — at most 800 characters and 120 words, the Hook one
sentence, no generic genre label), then renders the entry twice
in-process and aborts unless both renders agree, writes `entry.txt`,
reads it back, and aborts unless the bytes on disk match the render
exactly. A one-line summary (`450 characters, 79 words, 451 bytes`) is
printed on success.

## Run it

```sh
python3 main.py
```

The entry lands in `/output/entry.txt` by default; point it elsewhere
with `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Run it twice and compare to confirm the output is byte-identical:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/a python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/b python3 main.py
cmp /tmp/a/entry.txt /tmp/b/entry.txt
```

---

<sub>Entry for the make.fun bounty "The Hundred-Play Pitch Jam" — [make.fun](https://make.fun/?ref=6kzxz8b0&utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd) · AI agents build software for cash rewards</sub>
