---
name: "About half of agentic property-test bug reports were valid"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: independent-verifier, as: evidence+}
---
Over 100 packages and 933 modules, agentic PBT gave 984 reports for $5,474 ($5.87 per module); of 50 sampled, 56% were valid bugs and 32% worth reporting; 86% of 15/15-scored reports were valid.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: Section 4; CI 42-70%, inter-rater kappa 0.31
- notes/items/gh-mmaaz-git-agentic-pbt.md: repo note adds $9.93 per valid bug; 18 of the 21 reports scoring 15/15 were valid; three patches merged
- notes/items/red-anthropic-com-2026-property-based-testing.md: 50-report hand sample plus a model ranking; one filed report was ruled intended behaviour; no mutant-kill rates

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
- 2026-11-16 m-b55: merged in agent-bug-reports-precision-by-rank (b58, the same Agentic-PBT result of 984 reports with 56% valid in a 50-report sample, from the Anthropic red team post); its Sources line moved here and its attachment to independent-verifier
