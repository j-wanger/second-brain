---
name: Trim context in steps so the prompt cache survives most turns
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Mask old output in steps rather than every turn, so the cached prompt prefix is not broken on each turn.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: polling option of LastNObservations
- notes/items/gh-jetbrains-research-the-complexity-trap.md: the polling field changes the cut only every few steps
- notes/items/arxiv-org-abs-2604-03515.md: SWE-agent's polling parameter changes truncation only every N steps, keeping the prompt-cache prefix stable
- sources/repos/anthropics__claude-quickstarts.md: computer-use loop keeps (total % 40) + 3 screenshots, so the removed set and the prefix change once every 40 turns
- sources/repos/qybaihe__mu.md: packages/kyrn-judge/src/extension/features/forgetting.ts; old tool results are cut to head and tail only in the outgoing request, only as context use crosses 50, 70 and 85%, and the shrunk set only grows

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 b53: Sources line from the Complexity Trap repo
- 2026-11-17 b80: Sources line from the scaffold taxonomy
- 2026-11-17 b113: Sources line from the claude-quickstarts repository; statement unchanged
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to stable-prefix-for-cache (consolidation): masking in steps keeps the cached prefix unchanged most turns
