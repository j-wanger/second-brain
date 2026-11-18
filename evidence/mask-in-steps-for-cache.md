---
name: Trim context in steps so the prompt cache survives most turns
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Mask old output in steps rather than every turn, so the cached prompt prefix is not broken on each turn.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: polling option of LastNObservations
- notes/items/gh-jetbrains-research-the-complexity-trap.md: the polling field changes the cut only every few steps
- notes/items/arxiv-org-abs-2604-03515.md: SWE-agent's polling parameter changes truncation only every N steps, keeping the prompt-cache prefix stable
- sources/repos/anthropics__claude-quickstarts.md: computer-use loop keeps (total % 40) + 3 screenshots, so the removed set and the prefix change once every 40 turns

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 b53: Sources line from the Complexity Trap repo
- 2026-11-17 b80: Sources line from the scaffold taxonomy
- 2026-11-17 b113: Sources line from the claude-quickstarts repository; statement unchanged
