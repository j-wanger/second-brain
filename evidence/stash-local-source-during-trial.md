---
name: Hide local source during a trial to force use of a remote code tool
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To make an arm use a remote code-search tool, move local source aside for the trial and restore it after, keeping files the agent wrote; a scaffold mode leaves empty placeholder files for edit-in-place tasks.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/core/isolation.py hide and scaffold modes (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
