---
name: "Vary task wording on purpose with a specificity by blast-radius matrix"
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Compose test prompts from phrase templates on a matrix of axes, such as specificity S0-S3, blast radius B0-B3 and risk R0/R1 (32 prompts per family), so the wording's effect on the agent can be read per cell.

## Sources
- notes/items/arxiv-org-abs-2604-04978.md: 4x4x2 matrix per task family, 128 prompts; one run per prompt; the authors say the blast-radius trend is confounded by task mix

## History
- 2026-11-16 b42: created from the permission-gate stress test
- 2026-11-16 f-b42: Sources line corrected (verifier b42, log 5867): the confound the authors admit is task mix, not one run per prompt
- 2026-11-17 b73: Sources line from the MCP description-smells paper
- 2026-11-17 f-b73: verifier b73 (log 11250): MCP description-smells Sources line removed; one model-written specificity ladder is a different technique, now specificity-ladder-of-queries
