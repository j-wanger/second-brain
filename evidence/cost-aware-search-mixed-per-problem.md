---
name: A cost-aware search won some problems and lost others
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
On ALE-bench private evaluation, one cost-aware evolution search scored 1722 on one problem against 1700 and 1452 for other searches, but 1387 on another against 1525, one seed per method.

## Sources
- sources/repos/chchenhui__frugalevo.md: runs/budget1_gpt56_alebench/private_summary.csv, ahc016 and ahc025; the run name implies a small dollar budget; no fairness notes

## History
- 2026-11-17 b118: created from the FrugalEvo repo
