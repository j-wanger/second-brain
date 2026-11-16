---
name: A structured review agent beat a general agent at a fraction of the tokens
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With the same model, a structured review agent scored 25.1% SEM-F1 against 11.6% for a general coding agent, using 385K tokens against 5,664K.

## Sources
- notes/items/arxiv-org-abs-2608-09290.md: OpenCodeReview Table 3; no ablation isolates a module; dataset likely same-group origin; LLM-judge matching; recall lower than the general agent on all five shared backends; against another agent the token gap is 1.2x

## History
- 2026-11-16 b33: created from OpenCodeReview
