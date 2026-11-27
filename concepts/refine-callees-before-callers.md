---
name: Order interdependent changes by their actual dependencies
aliases: [output coupling, callee-before-caller refinement, dependency-order refinement]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: localize-the-edit-site, type: overlaps, why: "shared: an edit that fixes one target can break another; differs: here the targets are parts that call each other, and the fix is an order"}
  - {to: propagate-invalidation, type: borrows_from, why: "uses the recorded dependencies to decide which part may change next"}
---
When a loop refines interdependent parts, fixing one can break its callers and the loop can oscillate. Order changes by actual dependencies and checks; callee-first is one option, not a fixed order.

## Implementations
- notes/items/arxiv-org-abs-2610-15708.md: SpecForge makes an entity's spec eligible for rewriting only if it fails and all its callees are solved or exhausted; one spec changes per edge, and the whole module is regenerated and retested
- notes/items/arxiv-org-abs-2604-06373.md: a feature-driven human-in-the-loop build checks each feature's backend and database with curl or Postman before building its frontend (anecdote, unmeasured)

## History
- 2026-11-16 b56: created from SpecForge; no idea covered refinement order across dependent parts; statement requires callees to pass tests, since building on unchecked earlier code in dependency order hurt (own-earlier-code-order-hurt)
- 2026-11-16 f-b56: specforge-solve-and-transfer (evidence+) attached, carrying the Figure 3c ablation that names callee-before-caller ordering the largest single contributor (verifier b56, log 8600); statement unchanged
- 2026-11-17 b79: refined with the design-issues study of AI IDE-built projects; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/4 (sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md); reviewer-accepted wording (review/harness-engineering-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
