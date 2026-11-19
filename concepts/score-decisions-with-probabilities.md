---
name: Score an agent's discrete decisions by their probabilities, not only the pick
aliases: [typed decision questions, calibrated decision scoring]
kind: pattern
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: open-output-over-multiple-choice, type: contrasts, why: "that one avoids offered options for open output; here sub-decisions that are discrete choices in real use are posed as options, scored with their probabilities"}
---
Pose an agent's discrete sub-decisions, such as which tool comes next or whether the task is finished, as typed questions each model answers with a probability over the options. Then compare models on accuracy and calibration.

## Implementations
- sources/repos/TianyuCodings__S1-Arena.md: S1-Arena poses sub-decisions (next tool, task finished) as typed questions every model answers with a probability distribution, scored by accuracy and Brier score (unmeasured as a design)
- sources/repos/getzep__graphiti.md: only the two dedupe decisions go to a decision model answering with probabilities (duplicate at 0.7, contradiction at 0.8); generation stays on a general LLM (unmeasured)

## History
- 2026-11-17 f-b106: created (verifier b106, log 15188): S1-Arena's typed-decision item moved from answers-code-reads-go-through-typed-tools; no idea held scoring decisions by their probabilities
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
