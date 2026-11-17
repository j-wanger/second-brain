---
name: In a reproduction-test agent, the run-and-review loop carried most of the result
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
In ReProAgent's ablation, removing the feedback and review loop cut fail-to-pass rates from 56.9/60.1 to 18.8/22.9; removing localization, root cause or test planning cost much less, planning only 2.3 to 4.7 points.

## Sources
- notes/items/arxiv-org-abs-2607-09123.md: Table 7, Qwen3-Coder, SWT-bench lite/verified; turning the loop off also skips running the test, so the drop bundles execution, a deterministic retry and the model review; one run at temperature 0.7

## History
- 2026-11-16 b56: created from ReProAgent
