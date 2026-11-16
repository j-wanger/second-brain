---
name: A tenth of reference patches failed their own quality gate
status: dropped
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
11% of mined tasks were dropped because the reference patch itself failed a quality gate.

## Sources
- notes/items/arxiv-org-abs-2611-02440.md: Sec. 3.3; the gate is LLM-judged rubrics (Clarity, Design, Repository fit)

## History
- 2026-11-16 b27: created from SessionFarmer
- 2026-11-16 f-b27: marked dropped (verifier b27, log 3496): the gate is an LLM rubric of clarity, design and repository fit, so failing it does not show the reference or scoring code was faulty; no idea's statement is tested by it
