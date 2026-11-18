---
name: A cost-aware search led on most problems but not all
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On ALE-bench private evaluation, one cost-aware evolution search was best or tied-best on 7 of 10 problems against four other searches, and behind on ahc024, ahc025 and ahc026; one seed per method.

## Sources
- sources/repos/chchenhui__frugalevo.md: runs/budget1_gpt56_alebench/private_summary.csv; the 7 of 10 count is the note author's; the run name implies a $1 budget; no fairness notes; a different task set from the paper's matched-or-beat finding (frugal-search-beat-baselines-per-dollar)

## History
- 2026-11-17 b118: created from the FrugalEvo repo
- 2026-11-17 f-b118: restated whole (7 of 10 problems, behind on three) and moved from no-weighted-composite-score to cost-beside-accuracy (verifier b118: the repo reports no combined score, and the old statement picked one win and one loss)
