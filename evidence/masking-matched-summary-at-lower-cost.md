---
name: Masking old tool output matched model summaries at lower cost
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence+}
---
On SWE-bench Verified across five model setups, masking old tool output and model summarization both cut cost about 50% against raw history in four of five setups; masking was cheapest in four, with solve rates within about one point.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: Table 1, 500 instances; no repeats reported
- notes/items/gh-jetbrains-research-the-complexity-trap.md: repo study restates the abstract: masking halves cost against the raw agent and matches, sometimes slightly beats, summary solve rates

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 b53: Sources line from the Complexity Trap repo
