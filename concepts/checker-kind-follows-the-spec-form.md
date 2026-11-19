---
name: Choose example tests or property checks by how correctness can be stated
aliases: [property-based testing, choosing the checker kind]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: deterministic-baseline-first, type: overlaps, why: "shared: both choose the kind of check; differs: that one decides code against model judgment, this one which code check fits the form of the spec"}
  - {to: union-of-checkers-catches-more, type: supports, why: "checkers of different kinds miss different cases"}
---
Choose a checker by how correctness can be stated: one expected output per input suits example tests, while a relation that must hold across inputs needs property checks over generated inputs.

## Implementations
- notes/items/arxiv-org-abs-2610-34487.md: property-test writers found bugs in programs that were mostly wrong results, which only a property oracle could catch
- notes/items/arxiv-org-abs-2605-15229.md: a property-based-testing prompt raised planted-bug recall over an open failing-test prompt

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: choosing the kind of checker); the proposed clause that a model judge serves what neither can state was dropped, since code before model judgment is the signed deterministic-baseline-first
