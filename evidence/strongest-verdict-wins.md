---
name: Overlapping guards resolve to the strongest verdict
kind: technique
attached_to:
  - {to: union-of-checkers-catches-more, as: technique}
---
Evaluate every guard, then pick one verdict by strict priority (halt, deny, block, ask, modify, allow) and join all their reasons.

## Sources
- notes/items/gh-eqtylab-cupcake.md: engine/synthesis/mod.rs; global policies run first and stop the run on a block
- notes/items/code-claude-com-docs-en-hooks.md: a pre-tool hook returns allow, deny, ask or defer, and deny wins across hooks
- notes/items/gh-kornysietsma-tool-gate-hook.md: every rule is evaluated and every match kept; deny over ask over allow regardless of file order; the deciding rule is logged

## History
- 2026-11-16 b36: created from Cupcake
- 2026-11-16 f-b36: moved from guard-fails-closed to union-of-checkers-catches-more (verifier b36, log 4934): resolving several working guards' verdicts by priority combines checkers and involves no guard failure
- 2026-11-16 b43: Sources line from the Claude Code hooks reference; statement unchanged
- 2026-11-16 b46: Sources line from tool-gate-hook
