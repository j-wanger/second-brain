---
name: A do-nothing agent scored 38% on tau-bench
kind: finding
attached_to:
  - {to: obligations-before-prohibitions, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
On tau-bench a do-nothing agent scored 38%, because impossible tasks pass when the state is unchanged; an agent dumping the database scored 40% through substring match.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC, reproduced with a patch under benchmarks/tau-bench
- notes/items/gh-uiuc-kang-lab-agentic-benchmarks.md: ABC repo, tau-bench exploit-1 and exploit-2 patches against a pinned upstream commit

## History
- 2026-11-16 b26: created from the ABC checklist paper
- 2026-11-16 b29: Sources line from the ABC repo; statement unchanged
- 2026-11-19 b169: also attached to trivial-baseline-beside-skewed-scores (consolidation), kept on check-the-scoring-instrument: a do-nothing answer scored 38% because impossible tasks dominate passes
