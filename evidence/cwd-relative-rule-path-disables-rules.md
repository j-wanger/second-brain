---
name: Rules loaded by a working-directory-relative path turn off after a cd
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A hook loaded its rule files by a glob relative to its working directory, so an agent changing directory silently turned every rule off, with no error.

## Sources
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: core/config_loader.py read in code; open issues plugins #6339 and #5707

## History
- 2026-11-16 b66: created from the hookify repo study
