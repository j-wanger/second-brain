---
name: A context-masking window tuned on one scaffold failed on another
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
Reusing one scaffold's masking window (M=10) on another scaffold, which keeps retry turns, degraded results drastically; after tuning to M=58 they matched, so the window is a per-scaffold setting.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: section 5.1, OpenHands
- notes/items/gh-jetbrains-research-the-complexity-trap.md: figure 5a; M had to be retuned for OpenHands

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 b53: Sources line from the Complexity Trap repo
