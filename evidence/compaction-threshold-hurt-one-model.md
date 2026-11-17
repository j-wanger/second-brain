---
name: A lower compaction threshold hurt one model and not two others
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
The compaction threshold had no measurable effect on two 1M-context models, but one 400K-context model dropped on PaperBench from about 0.60 at 260K and above to about 0.38 at 160K.

## Sources
- notes/items/arxiv-org-abs-2610-31778.md: results sections; few tasks, one scaffold, four models, and one model rarely compacted

## History
- 2026-11-16 b63: created from the compaction-friendly benchmarks paper
