---
name: Distill transcripts in code, analyze each with a model, gate filing on an auditor
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
To mine an agent's own transcripts: code distills each to user text, abbreviated tool calls, tool errors and assistant text; one model session per transcript reports; a synthesizer merges; filing waits for an independent auditor's SAFE_TO_SHARE verdict.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: distill.py, file-issues.sh and self-improvement.md; redaction runs in three layers (pattern rules, contextual identifiers, a fresh-eyes adversarial review); unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
