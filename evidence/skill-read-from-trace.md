---
name: Count a skill as used only from a fetch in the trace
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Detect skill use deterministically from the trace: count only a Skill tool call, a read of the skill file, or a shell read of its path; seeing the skill's name in the listing does not count.

## Sources
- notes/items/arxiv-org-abs-2608-04828.md: benchmark/_scripts/score_trace.py, _detect_skill_content_access
- sources/repos/JinyiHan99__Skill-Use-Bench.md: score_trace.py also counts reads inside sub-agents; a Glob or ls listing and coincidentally matching behaviour do not count

## History
- 2026-11-16 b33: created from Skill-Use
- 2026-11-17 b96: Sources line from the Skill-Use-Bench repo
