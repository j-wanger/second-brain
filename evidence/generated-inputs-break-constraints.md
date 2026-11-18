---
name: "Two in five model-written test inputs broke the input constraints"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: checker-sees-intent-not-code, as: evidence+}
---
In a pilot, 40.10% of LLM-written test inputs broke the program's stated input constraints, so such tests would fail correct programs.

## Sources
- notes/items/arxiv-org-abs-2404-10304.md: Section 1 pilot, gpt-3.5-turbo

## History
- 2026-11-16 b55: created, from the TrickCatcher paper note
- 2026-11-16 b55: attached evidence+ to checker-states-input-domain (new, NL2Contract)
