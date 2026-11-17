---
name: Count only the items that separate the systems compared
aliases: [effective sample size, n_eff, degenerate tasks]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For a set of compared systems, drop items every one of them solves or every one fails; the rest is the effective size, a property of benchmark plus comparison set. Dropping them widens the visible spread but adds no power.

## Sources
- notes/items/arxiv-org-abs-2609-17394.md: Sec. 3.1 and Fig. 4, p0_neff_gate.py; the paired test already ignores those items
- notes/items/gh-intel-dokimi.md: dokimi flags items where the no-skill arm already scores 0.9 or more, or every arm scores 0, as adding no power
- notes/items/preview-aclanthology-org-ingest-acl-2026-findings-acl-1976.md: a planted bug killed by every variant or by none yields no discordant cells for a sign test (the note's adaptation, unmeasured)
- notes/items/arxiv-org-abs-2604-00594.md: the note would use per-item difficulty to find planted items every variant catches or every one misses, which never yield discordant cells, and replace them (inferred)
- sources/repos/Adkid-Zephyr__resolution-audit.md: p0_neff_gate.py and fig4, 209 informative tasks

## History
- 2026-11-16 b7: created from the SWE-bench convergence audit
- 2026-11-16 b8: Sources line from dokimi; statement unchanged
- 2026-11-16 b29: Sources line from the SWE-Mutation final PDF note; statement unchanged
- 2026-11-17 b76: Sources line from the agentic-benchmark IRT paper; statement unchanged
- 2026-11-17 b86: Sources line from the resolution-audit repo
