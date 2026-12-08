# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/AryFlows/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/AryFlows/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A paste-ready prompt formula that makes an AI coding agent ship a clean,
zero-bug TypeScript app in one pass: strict compiler flags with no escape
hatches, errors as values, tests first, and a green-or-blocked verification
loop that ends in exit-code proof instead of a claim.

## What it writes

The program writes one paste-ready prompt whose backbone is a strict type
regime: the toughest compiler switches stay on, `any` and unchecked casts
are off the table apart from constant assertions, and outside data enters
as `unknown` until a guard or schema narrows it. Around that sits a
verify-until-green loop — tests first, then the smallest implementation,
then typecheck, lint, test, and build gates in fixed order, with a diff
audit and another pass whenever a gate fails, ending either in exit-code
proof that all four passed together or an honest blocked report naming the
exact error. Four placeholders for the app, stack, users, and features let
the identical text drive any TypeScript build, while a no-questions rule
tells the agent to pick the safest default for anything unspecified and
record the assumption instead of stalling.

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
