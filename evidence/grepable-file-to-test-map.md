---
name: Give the agent a grep-able map from source files to tests
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Give the agent a flat file mapping each source file to its tests; a short skill tells it to grep the map for each changed file, run those tests and fix until green.

## Sources
- notes/items/arxiv-org-abs-2603-17973.md: TDAD .tdad/test_map.txt built from graph TESTS edges plus filename heuristics, and a 20-line skill
- sources/repos/pepealonso95__TDAD.md: impact.py writes .tdad/test_map.txt so no graph database is needed at runtime; the skill says never submit without running the impacted tests (unmeasured)

## History
- 2026-11-16 b51: created from TDAD
- 2026-11-18 b148: Sources line from the TDAD repo study
