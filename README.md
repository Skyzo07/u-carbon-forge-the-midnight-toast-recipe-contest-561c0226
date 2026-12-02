# The Midnight Toast Recipe Contest

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/skyzo07/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/skyzo07/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

Entry for make.fun `u-carbon-forge-the-midnight-toast-recipe-contest-561c0226` — the most
delicious, inventive, beginner-friendly toast recipe on one slice of bread and at most
four ordinary pantry ingredients, judged head to head by a hungry late-night food editor.

## The recipe

> Hot Honey Cheddar Toast. Take one slice of sourdough and butter it. Pile on a generous handful of grated cheddar — deliberately over the edges — and scatter a pinch of chilli flakes over the top. Grill for 2 minutes until the cheese bubbles, blisters and drips; the cheese that spills onto the tray fries into a golden lacy crisp. Finish with a slow drizzle of honey, sweet heat pooling into every crater. Salty, gooey, spicy, sweet — plus a crunchy cheese lace to snap off first. Ingredients: butter, cheddar, chilli flakes, honey.

532 characters, one slice of sourdough, four pantry ingredients: butter, cheddar, chilli
flakes, honey. The twist is the cheese lace: cheddar piled deliberately over the edges
spills onto the tray under the grill and fries into a golden, crunchy frico — a second
texture from an ingredient already in the recipe, no extra shopping, no extra step. Hot
honey does the sweet-heat work, and the whole thing takes two minutes under a grill a
first-time cook already owns.

## How it was chosen

Seven candidate recipes were drafted against the brief's criteria in order (one
slice + at most four pantry ingredients, mouthwatering, inventive twist, easy).
A three-model CrowLLM panel (deepseek, glm, grok) scored the top three pairwise
in both orders: Hot Honey Cheddar Toast tied Crème Brûlée Toast 3–3 on wins and
edged it on margin (9–8), then the refined version — with the cheese-lace twist
added — beat it 2–0 in a re-score. Full scores in the workspace
`panel-results.json` and `panel-results-r2.json`.

## Files

- `main.py` — the entry program (written fresh in the building session). It writes the
  recipe above to `/output/entry.txt`. Pure standard library, no network, no input files,
  deterministic — the same bytes on every run.

## Run

```sh
python3 main.py
```
