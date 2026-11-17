---
name: The top of a converged leaderboard cannot be ordered
aliases: [SWE-bench top entries indistinguishable]
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On SWE-bench Verified the top ten all solve 285 tasks and all fail 51, leaving 164 of 500 informative. A paired exact test separated 0 of 29 adjacent top-30 pairs there, but 14 of 23 on the 2,294-task Test split.

## Sources
- notes/items/arxiv-org-abs-2609-17394.md: 254 submissions audited from published verdicts; Holm-adjusted and raw p-values
- sources/repos/Adkid-Zephyr__resolution-audit.md: reproduction package, asserts 285/51/164 over 134 public submissions; single snapshot, no re-runs

## History
- 2026-11-16 b7: created from the SWE-bench convergence audit
- 2026-11-17 b86: Sources line from the resolution-audit repo
