---
name: Combine example, rule and sequence checks by what must be shown
aliases: [property-based testing, choosing the checker kind]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: deterministic-baseline-first, type: overlaps, why: "shared: both choose the kind of check; differs: that one decides code against model judgment, this one which checks, combined where useful, fit what must be shown"}
  - {to: union-of-checkers-catches-more, type: supports, why: "checkers of different kinds miss different cases"}
---
Choose checks by what must be established: examples for known cases, broader rules for behaviour across many inputs, sequence checks where order and state matter. They complement each other; one expected answer does not make broader checks unnecessary.

## Implementations
- notes/items/arxiv-org-abs-2610-34487.md: property-test writers found bugs in programs that were mostly wrong results, which only a property oracle could catch
- notes/items/arxiv-org-abs-2605-15229.md: a property-based-testing prompt raised planted-bug recall over an open failing-test prompt

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: choosing the kind of checker); the proposed clause that a model judge serves what neither can state was dropped, since code before model judgment is the signed deterministic-baseline-first
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/3 (sources/owner/2026-11-26-walkthrough-verification-3-check-forms.md); reviewer-accepted wording (review/verification-3-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/3 (review/verification-3-metadata-2026-11-26.json): relation why (to deterministic-baseline-first)
