---
name: A loaded-but-inert arm separates loading a change from the change
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
When a change needs a loader or hook, test three arms: no hook, hook loaded but passive, hook active. The passive arm shows whether loading alone changes anything.

## Sources
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the preload's pass mode as an A/B control, versions 2.1.301 to 2.1.317
- sources/repos/gist__flamerix.md: the preload's pass mode loads and logs but arms every timer untouched

## History
- 2026-11-17 b78: created from the agent_summary gist
- 2026-11-17 b128: Sources line from the repo study of the same gist
- 2026-11-17 f-b128: statement drops the 5/5/0 fork counts (verifier b128, log 17735): a measured result about a technique is its own finding, summary-off-hook-cut-forks-to-zero
