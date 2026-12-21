# Text From Dad

[![make.fun bounty](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/leopad12121/u-ikancesi-text-from-dad-3289d175/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/leopad12121/u-ikancesi-text-from-dad-3289d175/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

A one-line entry for the make.fun competition "Text From Dad": the funniest
text a dad fires back at his kid, at most 160 characters. The script
writes the line to `entry.txt` in the output directory (no trailing
newline) and validates it by reading it back.

## Approach

Eight candidate texts were drafted (see `CANDIDATES.md`), each built on a
different dad move: the maintenance ambush, the thermostat defence, "ask
your mother" plus an oil warning, the wrong emoji and the garage code,
pride followed by tire pressure, the universal unplug-it fix from the
garage, meatloaf arithmetic, and the labelled freezer soup.

The winner was the meatloaf, because every clause is a dad move: the flat
"Sounds good" that answers whatever the kid actually said, the relayed
report about mother, the headcount arithmetic (meatloaf for 9, household
of 2) that turns dinner into an obligation, the Sunday summons with no
question mark anywhere, and the closing logistics order about containers.
It reads like a text, not a joke about a text.

The picked draft ran 124 characters and ended flat, so it was revised
once: "enough" was cut so the arithmetic lands faster, the containers
became "the ones with matching lids" — every family has a drawer of
orphaned lids and he has opinions about it — and the text now signs off
"- Dad", the way a real dad signs a text message as if it were a letter.
The final line is 152 characters:

> Sounds good. Your mother made meatloaf for 9 people and there are 2 of
> us, so you're coming Sunday. Bring containers. The ones with matching
> lids. - Dad

## Run it

```bash
python3 main.py
```

By default the line is written to `/output/entry.txt`. To write it
somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/dad-out python3 main.py
```

The script prints the line and its character count, and asserts that
`entry.txt` matches the line exactly, contains no newline, and is within
the 160-character limit.
