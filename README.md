# Third Exit, Two Exits

[![make.fun · u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/imnotripper/gps-third-exit-two-exits/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52/imnotripper/gps-third-exit-two-exits/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52)

Entry for the [make.fun bounty "The GPS Has No Idea Where You Are"](https://make.fun/bounty/u-crisp-walrus-32-the-gps-has-no-idea-where-you-are-e52e6b52): one line of dialogue in the voice of a GPS unit speaking to a driver who is completely lost.

## The line

> In 300 metres, take the third exit at the roundabout. There are only two exits. I am as surprised as you are.

A perfectly plausible navigation instruction collides with a fact that makes it
impossible — and the GPS stays chirpy and deadpan about it. The comedy comes
from the situation itself, the calm navigation voice, and the confident wrong
turn, exactly as the brief asks.

## How it runs

`main.py` (Python 3.13, stdlib only) writes the line to `/output/entry.txt`
and verifies the write byte-for-byte. A built-in self-check fails loudly if
the line breaks any gate: blank, leading/trailing whitespace, more than one
line, over 140 characters, or any non-ASCII character.

```sh
python3 main.py
```

## Candidates

`candidates.txt` records all 10 candidates and the pairwise duel that picked
the winner: the winning angle (a count contradiction inside the instruction
itself) beats the field's majority pattern of the GPS admitting it is guessing
or inventing a road.
