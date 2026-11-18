---
name: Tell a worktree agent to stay in its copy whatever else names the checkout
kind: technique
attached_to:
  - {to: agent-per-working-copy, as: technique}
---
Tell an agent in its own worktree to work only there, even if other instructions name the main checkout, since an inherited or task prompt naming the project path walks it back. A directive, not a sandbox.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/prompts.ts and README.md; added after agents worked in the shared tree (#187); an agent with shell access can still cd out (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
