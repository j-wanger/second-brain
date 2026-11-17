---
name: Mark unparsed commands opaque and fail closed
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Split each shell command into file and network operands with a per-program grammar; anything the grammar cannot parse is marked opaque and fails closed.

## Sources
- notes/items/arxiv-org-abs-2609-11028.md: sec 4.4
- notes/items/arxiv-org-abs-2608-00947.md: Claim Plane's PreToolUse hook parses apply-patch and a small set of shell commands, fails closed on opaque shell, then checks the real diff against granted authority

## History
- 2026-11-16 b18: created from BenchShield
- 2026-11-16 f-b18: I5 grader-failure detail moved to guard-fails-closed Implementations (verifier b18)
- 2026-11-17 b84: Sources line from Claim Plane
