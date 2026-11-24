---
name: "One confidence cutoff applied almost all of one model's verdicts and almost none of another's"
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
With an auto-apply rule at confidence 0.95, one model applied 496 verdicts with 0 wrong (99.2% coverage), while another, correct on all resolvable cases, stated lower confidence and applied only 2 (0.4%).

## Sources
- sources/repos/garrytan__gbrain.md: evals/take-grading/README.md; one run per model over synthetic cases; the authors say the leader sits near the ceiling of clean synthetic evidence

## History
- 2026-11-23 b177: created from gbrain note item 46 (measurement lens)
