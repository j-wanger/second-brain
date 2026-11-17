---
name: A rule grader counted vacuous passes and scored its own errors as agent failures
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
A released rule-compliance grader had no not-triggered state, so a rule that never applied scored as success; a judge JSON parse failure scored 0.0, and a container permission error was scored as the agent failing.

## Sources
- notes/items/arxiv-org-abs-2601-10343.md: OctoBench evaluate.py and shipped sample; the paper says inapplicable items are excluded, the code does not exclude them

## History
- 2026-11-17 b80: created from OctoBench
