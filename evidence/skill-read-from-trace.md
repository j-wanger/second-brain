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
- sources/repos/UCSB-NLP-Chang__Skill-Usage.md: check_skill_usage.py counts Skill tool calls and Read calls on skill paths; a separate model judge scores skill-set coverage 1 to 5
- sources/repos/anthropics__skills.md: run_eval.py reads the stream: the first tool_use decides, true once the skill name appears in a Skill or Read call's input, false on any other tool
- sources/repos/langchain-ai__skills-benchmarks.md: trajectory.py counts a Skill tool call or a Read under a skills directory as an invocation; a validator also checks a starter skill came first; unmeasured

## History
- 2026-11-16 b33: created from Skill-Use
- 2026-11-17 b96: Sources line from the Skill-Use-Bench repo
- 2026-11-17 b107: Sources line from the Skill-Usage repo
- 2026-11-17 b114: Sources line from the anthropics/skills repo study
- 2026-11-18 b137: Sources line from the skills-benchmarks repo study
