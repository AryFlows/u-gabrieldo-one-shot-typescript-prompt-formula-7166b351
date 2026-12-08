# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/badge.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/AryFlows/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/AryFlows/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A paste-ready prompt formula that makes an AI coding agent ship a clean,
zero-bug TypeScript app in one pass: strict compiler flags with no escape
hatches, errors as values, tests first, and a green-or-blocked verification
loop that ends in exit-code proof instead of a claim.

## Run it

```bash
python3 main.py
```

Writes the formula to `/output/entry.txt` (honors `MAKEFUN_OUTPUT_DIR`).

## How to use

Paste the text into your coding agent and fill the four placeholders:
`{{APP}}`, `{{STACK}}`, `{{USERS}}`, `{{FEATURES}}`. The agent may only
report SHIPPED after `tsc`, lint, tests, and build all pass in one run,
with the commands and exit codes pasted as proof.
