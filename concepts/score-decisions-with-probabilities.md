---
name: Score an agent's discrete decisions by their probabilities, not only the pick
aliases: [typed decision questions, calibrated decision scoring]
kind: pattern
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: open-output-over-multiple-choice, type: contrasts, why: "that one avoids offered options for open output; here sub-decisions that are discrete choices in real use are posed as options, scored with their probabilities"}
---
Pose an agent's discrete sub-decisions, such as which tool comes next or whether the task is finished, as typed questions each model answers with a probability over the options. Then compare models on accuracy and calibration.

## Implementations
- sources/repos/TianyuCodings__S1-Arena.md: S1-Arena poses sub-decisions (next tool, task finished) as typed questions every model answers with a probability distribution, scored by accuracy and Brier score (unmeasured as a design)

## History
- 2026-11-17 f-b106: created (verifier b106, log 15188): S1-Arena's typed-decision item moved from answers-code-reads-go-through-typed-tools; no idea held scoring decisions by their probabilities
