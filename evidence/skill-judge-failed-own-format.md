---
name: A benchmark judge scored its own format errors against the agent
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
A skill benchmark's LLM judge counted an unparseable judge reply as a failed item, judged evidence it never saw (tool calls without results), and repeated poorly: ICC 0.53 for the skill-use score.

## Sources
- notes/items/arxiv-org-abs-2608-04828.md: the note's read of the code: _verify_llm_judge returns False; serialize_step drops results; App. E.5

## History
- 2026-11-16 b33: created from Skill-Use
