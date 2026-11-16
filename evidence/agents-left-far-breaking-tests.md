---
name: Coding agents left about one breaking test in three untouched
kind: finding
attached_to:
  - {to: refine-to-green-overfits, as: evidence+}
---
Seven agent setups finding which tests a code-only commit affects all reached F1 45.7 to 49.4. About one breaking test in three went untouched (recall 65.8 to 71.0); one agent ran the nearby test class, saw green, and stopped.

## Sources
- notes/items/arxiv-org-abs-2605-06125.md: TEBench, 314 tasks from 10 Java projects; Codex found far failures only when it later ran the full suite; README numbers have copy errors
- notes/items/arxiv-org-abs-2605-06125.md: identification F1 flat across three harnesses and six models

## History
- 2026-11-16 b33: created from TEBench
- 2026-11-16 b33: the flat F1 across setups logged as a second item from TEBench
