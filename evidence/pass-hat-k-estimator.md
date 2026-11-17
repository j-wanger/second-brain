---
name: Estimate pass^k per task from n trials
aliases: [pass^k]
kind: technique
attached_to:
  - {to: report-repeat-success, as: technique}
---
Run each task n times and count c successes; the unbiased chance that all k fresh trials succeed is C(c,k)/C(n,k), averaged over tasks. pass^1 equals mean success.

## Sources
- notes/items/arxiv-org-abs-2406-12045.md: tau-bench paper section 3 and run.py display_metrics; the note infers that with small n and k close to n the per-task value is just 0 or 1 and noisy
- notes/items/gh-mohsenhariri-scorio.md: scorio's pass_at_k.py computes Pass^k with a Beta-posterior interval; the note would report it per variant beside the catch rate
- sources/repos/ASSERT-KTH__vestige.md: variance.py computes pass^k as C(c,k)/C(n,k) beside unbiased pass@k per instance

## History
- 2026-11-16 b13: created from tau-bench
- 2026-11-17 b68: Sources line from scorio
- 2026-11-17 b86: Sources line from the vestige repo
