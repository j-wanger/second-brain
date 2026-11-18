---
name: Most agent failures were forbidden writes the tool accepted silently
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
On tau2-bench airline with gpt-4o-mini, 78% of failures were silent policy violations: tools executed forbidden but well-formed writes, the agent reported success, and the final state was wrong.

## Sources
- notes/items/arxiv-org-abs-2607-07405.md: Reason Less, Verify More; one domain, one budget model

## History
- 2026-11-16 b33: created from Reason Less, Verify More
- 2026-11-17 b120: Sources line from the Reason Less, Verify More code repo; statement unchanged
- 2026-11-17 f-b120: verifier b120 (log 16827): Reason Less, Verify More repo Sources line removed; the paper note (notes/items/arxiv-org-abs-2607-07405.md) is already the source of this 78% result
