---
name: The unit an agent generates per call changes the result
aliases: [generation granularity, whole module vs per function]
kind: tradeoff
parent: null
theme: harness-engineering
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: batch-judgments-by-shared-evidence, type: overlaps, why: "shared: how much one model call takes on moves the result; differs: that one is judging criteria batched by shared evidence, this one generation"}
---
How much an agent generates in one call is a design choice that moves the result: filling a whole module in one call can beat filling it one function at a time.

## Implementations
- notes/items/gh-commit-0-commit0.md: the baseline agent makes one aider call per target file; per-function filling was the ablated alternative

## History
- 2026-11-16 f-b14: created from evidence/whole-module-beat-per-function (b14, Commit0), which verifier b14 judged an item no idea covered (b14 store_gap), wrongly attached to small-shards-localize-failures
- 2026-11-16 b55: refined, Implementations line from Otter
- 2026-11-16 f-b55: Otter line removed (verifier b55, log 8402): whole functions instead of diffs is an output-format choice with code building the diff, not how much is generated per call; moved to deterministic-baseline-first; statement unchanged
- 2026-11-17 b125: vary-test-context-per-prompt (technique) attached from the TestGenEval repo study; statement unchanged
- 2026-11-18 b153: overlaps relation to batch-judgments-by-shared-evidence (new, from the Sauron repo study); statement unchanged
