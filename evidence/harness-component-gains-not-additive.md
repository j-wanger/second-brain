---
name: Harness component gains did not add up, and prompt prose regressed
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Swapping in one evolved component at a time scored memory 75.3, tools 73.0, middleware 71.9 and system prompt 67.4, the only regression; the single gains summed to +11.1 against +7.3 for the full harness.

## Sources
- notes/items/arxiv-org-abs-2604-25850.md: Agentic Harness Engineering; single seed; the evolved gains sat in a 525-line regex middleware injecting hints after events, plus five memory lines

## History
- 2026-11-16 b17: created from Agentic Harness Engineering
