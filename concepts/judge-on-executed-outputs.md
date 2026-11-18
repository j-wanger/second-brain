---
name: Show a code judge real outputs, never ask it to predict them
status: dropped
aliases: [execution-grounded judging, no predicted outputs]
kind: principle
parent: grade-by-world-evidence
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: self-correction-needs-external-signal, type: borrows_from, why: "both give the model what the code actually did; that one for debugging, this one for choosing between programs"}
---
Applied to a model judging code: run the programs on chosen inputs and show it the actual outputs. Asking it to predict outputs, or to compare code by reading, gives a weaker judgment.

## Implementations
- notes/items/arxiv-org-abs-2502-14382.md: S* has the model write inputs that split two output groups, runs both programs, and lets the model judge the real outputs

## History
- 2026-11-16 b55: created from the S* paper note, as a child of grade-by-world-evidence: it adds the rule of executed over predicted outputs for a code judge
- 2026-11-16 f-b55: dropped (verifier b55, log 8410): run-the-change-to-verify already holds that reading code gives a weaker judgment than running it; S* moved there as an Implementations line
