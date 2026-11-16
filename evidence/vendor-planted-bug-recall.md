---
name: A vendor reports near-full recall on its own planted bugs
status: dropped
kind: finding
attached_to:
  - {to: planted-ground-truth, as: evidence+}
---
On its own 21 planted-bug cases with clean controls, a pre-push reviewer vendor reports 150 of 153 bugs found with Opus 5.5 at about $0.43 per review, and 115 of 153 with GPT-6.1-sol.

## Sources
- notes/items/gh-openqodex-openqodex.md: vendor numbers on a dev split, own plants and own word matcher, unverified; the note warns the plants may be written to be found

## History
- 2026-11-16 b14: created from OpenQodex
- 2026-11-16 f-b14: dropped (verifier b14: a vendor's recall on its own plants, scored by its own word matcher, is a benchmark score, not a result about planting, and the note says not to quote it as evidence); kept as a case-to-avoid line on planted-ground-truth
