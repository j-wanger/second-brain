---
id: evaluation/2
theme: evaluation
question: How is task difficulty gauged, and how are tasks banded by size and horizon?
principle: Band tasks by size and horizon, report results per band, and gauge difficulty by measured agent outcomes and spent budget rather than author labels or human completion time.
check: 'Inspect the task metadata and the results table. PASS: each task has a size and horizon band, each difficulty tier is shown with measured success, turns or cost, a failure counts as hard only above a stated spent-budget threshold, and results are reported per band. PARTIAL: bands or tiers exist but rest only on author labels or human time, or results are pooled across bands. GAP: no difficulty, size or horizon information is recorded.'
status: proposed
ideas:
- keep-eval-tasks-comparable-in-size
- success-decays-with-horizon
- check-difficulty-labels-against-outcomes
- human-time-is-a-chosen-difficulty-scale
- understanding-not-editing-limits-agents
- task-hardness-by-spent-budget
loose: []
from:
- evaluation/4
audit: passes
---
**Default:** Band tasks by size and horizon, report results per band, and gauge difficulty by measured agent outcomes and spent budget rather than author labels or human completion time. Keep tasks comparable in size within a band and include the horizons the claim covers. Count a failed attempt as hard only if it spent real budget; a refusal, clarification request or setup error settles nothing.
**Why:** Author difficulty labels only roughly tracked agent outcomes, and human-time scales shifted several-fold with the reference humans. On a task far larger than the rest a score mostly measures size, and on chained tasks success fell close to per-step reliability raised to the step count.
**Changes when:** None known yet

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
