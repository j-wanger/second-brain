---
merged_into: agentic-pbt-reports-half-valid
name: Half of agent bug reports were valid; top-ranked ones mostly were
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
An agent filed 984 bug reports across about 100 packages; in a 50-report hand sample 56% were valid and 32% worth reporting, against 86% and 81% among top-ranked reports. Of five filed upstream, three fixes merged.

## Sources
- notes/items/red-anthropic-com-2026-property-based-testing.md: 50-report hand sample plus a model ranking; one filed report was ruled intended behaviour; no mutant-kill rates

## History
- 2026-11-16 b58: created from the Anthropic red team property-based testing post
- 2026-11-16 m-b55: merged into agentic-pbt-reports-half-valid (b58, the same Agentic-PBT result of 984 reports with 56% valid in a 50-report sample, from the Anthropic red team post)
