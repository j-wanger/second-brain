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
- notes/items/gh-javierbrea-eslint-plugin-boundaries.md: the plugin lets the last matching policy decide, with disallow over allow per policy; a policy list an agent writes could flip a verdict by order alone (the case to avoid)
- notes/items/learn-chatgpt-com-docs-agent-configuration-rules.md: Codex command rules: when several match, the strictest wins, forbidden then prompt then allow
- notes/items/learn-chatgpt-com-docs-hooks.md: in Codex any deny wins across concurrent hooks, but competing rewrites resolve by nondeterministic completion order (the case to avoid for rewrites)
- sources/repos/eqtylab__cupcake.md: synthesis/mod.rs (halt over deny or block over ask over modify over allow; modifications deep-merged, highest priority wins a key); global policies run first and a global block ends evaluation
- sources/repos/kornysietsma__tool-gate-hook.md: src/policy.rs takes the maximum decision over all matching rules; no match passes through to the agent's own permission flow

## History
- 2026-11-16 b36: created from Cupcake
- 2026-11-16 f-b36: moved from guard-fails-closed to union-of-checkers-catches-more (verifier b36, log 4934): resolving several working guards' verdicts by priority combines checkers and involves no guard failure
- 2026-11-16 b43: Sources line from the Claude Code hooks reference; statement unchanged
- 2026-11-16 b46: Sources line from tool-gate-hook
- 2026-11-17 b70: Sources line added, from eslint-plugin-boundaries
- 2026-11-17 b83: Sources line added from the Codex rules docs
- 2026-11-17 b85: Sources line from the Codex hooks study
- 2026-11-17 m-b83: union-merge repair: lanes' lines restored to base-then-appended order and this round's own new line shortened to fit the cap; no source dropped; statement unchanged
- 2026-11-17 f-m-b83: b85's Codex hooks line gets back 'for rewrites' in its tag, 'input' cut to fit the cap (verifier m-b83, log 13077): without it '(the case to avoid)' could read as covering deny-wins, which this item recommends
- 2026-11-17 b123: Sources line from the cupcake repo study
- 2026-11-18 b136: Sources line added from the tool-gate-hook repo study
