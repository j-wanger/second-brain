---
name: A loaded-but-inert arm separates loading a change from the change
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When a change needs a loader or hook, test three arms: no hook, hook loaded but passive, hook active. Forks per run were 5, 5 and 0, showing loading alone changed nothing.

## Sources
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the preload's pass mode as an A/B control, versions 2.1.301 to 2.1.317
- sources/repos/gist__flamerix.md: the preload's pass mode loads and logs but arms every timer untouched

## History
- 2026-11-17 b78: created from the agent_summary gist
- 2026-11-17 b128: Sources line from the repo study of the same gist
