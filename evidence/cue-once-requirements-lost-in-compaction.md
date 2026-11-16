---
name: Requirements stated once were lost in compaction, re-cued ones held
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Planted requirements cued once in an early user message fell from 82% and 87% adherence without compaction to 22% and 32% with it; requirements that tool traffic kept re-cueing held at 89-100%.

## Sources
- notes/items/neurips-cc-virtual-2026-176245.md: 1,175 trajectories on tau-bench retail and AppWorld; abstract only; planted output-format rules, not judgment practices; a Llama-3.3-70B replication showed the same split

## History
- 2026-11-16 b12: created from the instruction-survival compaction study
