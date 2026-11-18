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
- sources/repos/SkeinRank__claim-plane.md: codex_guard.py; MCP and new tool handlers are not assumed read-only and fail closed until classified, with a model-visible denial reason

## History
- 2026-11-16 b18: created from BenchShield
- 2026-11-16 f-b18: I5 grader-failure detail moved to guard-fails-closed Implementations (verifier b18)
- 2026-11-17 b84: Sources line from Claim Plane
- 2026-11-17 b105: Sources line from the Claim Plane repo study
- 2026-11-18 b149: Sources line from the pi-hooks repo study
- 2026-11-18 f-b149: verifier b149 (log 19952): prateekmedia__pi-hooks line moved to guard-fails-closed; pi-hooks has a level classifier with no operand grammar; commands it cannot read get the strictest level, an instance of a guard that cannot check blocking; statement unchanged
