---
name: Models prompted to pick their own recovery did no better than a fixed rule
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Prompt-only routers choosing the recovery action scored 0.453 (Claude Sonnet 4.6), 0.328 (GPT-5.4) and 0.331 (GPT-5.4-nano); none beat the fixed always-restart rule.

## Sources
- notes/items/arxiv-org-abs-2607-19338.md: CodeRescue; withdrawn at the company's request; code departs from the paper (escalate context, calibration margin); n=360, single-shot function-level code

## History
- 2026-11-16 b51: created from CodeRescue
