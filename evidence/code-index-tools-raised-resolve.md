---
name: Adding code-index tools to a fixed harness raised resolve and localization
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With harness and model fixed, adding two code-index tools raised resolve from 41.9% to 50.4% (p=0.003, n=80) and localization acc@5 from 44.3% to 84.5%, at no cost difference (p=0.73); against a plain-search harness, 50.4% vs 45.3% (p=0.087).

## Sources
- notes/items/arxiv-org-abs-2606-22417.md: vendor grading its own feature; one model, ten unadjusted tests; the tools were called about 1.4 times per run, so rare use still moved localization
- conflicts with: bash-scaffold-matched-graph-tools
- sources/repos/TransformerOptimus__supercoder-eval.md: the repo's ablation table and README: +7.9 pp paired (n = 80, p = 0.003), turns 28.3 against 36.2, $2.30 against $2.84 per solve; against the grep harness +6.0 pp paired (n = 78, p = 0.087), marginal; three seeds, one model

## History
- 2026-11-16 b17: created from Code Isn't Memory
- 2026-11-16 b58: conflict line added for bash-scaffold-matched-graph-tools (CodeScout); statement unchanged
- 2026-11-17 b106: Sources line from the SuperCoder eval repo; statement unchanged
