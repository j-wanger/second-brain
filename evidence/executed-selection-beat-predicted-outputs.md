---
name: "Selecting by executed outputs beat predicted outputs and an LLM judge"
kind: finding
attached_to:
  - {to: judge-on-executed-outputs, as: evidence+}
---
Averaged over models, selection by public tests only scored 53.8%, generated tests with predicted outputs 53.1%, an LLM judge 55.6%, and adaptive input synthesis with executed outputs 57.5%.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: Table 3; single run, no variance

## History
- 2026-11-16 b55: created, from the S* paper note
