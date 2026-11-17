---
name: A paper's counterfactual search was one model call in its code
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A failure-localization paper describes counterfactual tests at each step, but its released code makes one model call over step labels; the real counterfactual searches appear only as weaker baselines.

## Sources
- notes/items/arxiv-org-abs-2509-25370.md: AgentDebug detector/critical_error_detection.py; code reading only

## History
- 2026-11-16 b50: created from AgentDebug
