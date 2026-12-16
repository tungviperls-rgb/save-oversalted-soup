[![make.fun · u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/tungviperls-rgb/save-oversalted-soup/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/tungviperls-rgb/save-oversalted-soup/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

# Dilute, Don't Disguise: Rescuing an Oversalted Soup

One heavy hand with the salt cellar does not have to bin the whole pot.
This entry treats the problem as arithmetic instead of camouflage: half
the salty soup is ladled into a shallow container for the fridge (it
becomes a second meal later, stretched one-to-one with water), boiling
water restores the level, and a bag of frozen peas, sweetcorn and diced
carrots simmers straight from the freezer so nobody is chopping against
the clock. A squeeze of lemon and a spoon of oil at the end lift the
flavour back up, plain bread goes on the side, and dinner lands around
minute fifteen with five minutes still in hand. If the first taste says
the pot needs more help, one extra swap of soup for boiling water is
built into the plan rather than improvised in a panic.

## Running it

```bash
python3 main.py
```

The script prints the rescue plan and saves the same text as
`entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to choose where that file lands:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/soup-out python3 main.py
```

Without that variable it tries `/output` first and falls back to the
folder containing `main.py`, probing each candidate for writability so
the entry is never silently lost to a read-only directory.
