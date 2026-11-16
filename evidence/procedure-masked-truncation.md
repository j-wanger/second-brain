---
name: A cheaper written procedure hid a truncation defect
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
A written procedure reached the same verdict at 35% of the tokens, but masked the truncation defect because the agent needed less evidence.

## Sources
- notes/items/arxiv-org-abs-2610-36114.md: Sec. V

## History
- 2026-11-16 b19: created from the tool-output delivery-loss paper
- 2026-11-16 f-b19: evidence- changed to evidence+ (verifier b19, log 2241: an outcome-only check missed the delivery loss, which argues for checking whether the evidence arrived separately; it does not show the split fails)
