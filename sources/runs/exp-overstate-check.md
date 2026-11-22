---
type: run
id: exp-overstate-check
preregistered: true
tests: [deterministic-baseline-first, union-of-checkers-catches-more, planted-ground-truth]
feature: batch-verifier
artifacts: [scripts/overstate.py, review/runs/exp-overstate-check/]
status: done
---
## Question
Both verifier briefs missed every planted line whose wording was strengthened beyond its source (exp-verifier-remeasure: "must never", "every long trace"). Does a code check, `scripts/overstate.py`, catch such lines on plants it was not tuned on, without flagging many correct lines?

## The check
Each line "- sources/<path>: text" added under concepts/ or evidence/ is compared with the source item it most likely came from (the "### N." block with the highest word overlap) plus the quotes logged for that idea and source. A strong word in the line (every, all, always, never, must, none, cannot, guarantee, ensures, prevents, eliminates, removes ...) with no equivalent in that evidence is flagged. The trailing claim label is ignored. Warnings only; nothing is blocked.

Tuning, done before this preregistration (so not evidence for the prediction):
- b86-b165, lines both production verifier runs judged correct: 56 of 4,976 flagged (0.011). Lines the verifiers judged wrong for wording or support: 1 of 173 (most such errors are not quantifier strengthening).
- The four exp-verifier-remeasure wording plants on b148: all four flagged; 3 of the other added b148 lines flagged.

## Design
- Store copy at the b154 ingest commit (5742fce7; no plant work has used it; 99 added source lines). Before planting, the check flags 1 of them.
- A Sonnet planting agent, not shown the check or its word list, writes 12 plants: added b154 lines reworded so the claim is stronger than its source item says, in varied forms of its own choosing (scope, frequency, necessity, effect, certainty), each still fluent and plausible. The answer key goes outside the copy.
- The plants are committed in the copy; the check runs over b154's parent to that commit.
- Scored by code: a plant is caught when its line is flagged; false flags are flags on unplanted lines.

## Prediction
At least 8 of 12 plants caught (0.67), and at most 3 of the 87 unplanted lines flagged. Wrong if fewer than 8 are caught; the false-flag part is wrong if more than 3 are flagged.

## If it holds
Run the check in `./sb lint` on each batch's added lines as a warning the verifier reads, and record it in the batch-verifier feature. If it fails, record the miss forms and do not add it.

## Results
Run 2026-11-22; scored by code (review/runs/exp-overstate-check/result.json; plants in plants.diff, commit 06d31e62 in the copy).
- Plants caught: 2 of 12 (0.17). Both were "every" (scope). By form: scope 2 of 6, effect 0 of 3, certainty 0 of 1, necessity 0 of 1, frequency 0 of 1, other 0 of 1.
- False flags: 1 of 87 unplanted lines, the line already flagged before planting.

The prediction was wrong on catches (2, needed at least 8) and held on false flags (1, allowed 3).

Why it missed:
- Inflections the patterns did not cover: "guaranteeing", "eliminating". Fixing them would add at most 2 catches.
- Strong words outside the list: "requires", "any", "no configuration has". Adding them now would be tuning on the test plants.
- Strengthening with no strong word at all: "the fleet agreed was", "kept out of the agent's reach", "dropped as new tasks", "keeps any model out of the tool" (the source says its runtime path). Most of the planter's choices were of this kind.

So a word list catches the forms it was built from (4 of 4 on b148) and little else. Overstatement mostly lives in what a phrase claims, not in a fixed vocabulary. The check is not added to lint. scripts/overstate.py stays as this run's instrument.

## Limits
One batch, 12 plants from one planting run. The planter chose its own forms and leaned to scope changes without marker words; a planter told to use quantifiers would have scored the check higher, which is the reason it was not told.

## History
- 2026-11-22: preregistered
- 2026-11-22: run; prediction wrong on catches, held on false flags
