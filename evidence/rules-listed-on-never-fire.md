---
name: Several rule forms load, list as enabled and never fire
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
In one rule hook, a file missing the name prefix was ignored silently, a short-form stop rule read a field that never exists, a bad regex never matched, and the list command (the model reading files) reported them enabled.

## Sources
- notes/items/gh-anthropics-claude-plugins-official-tree-main-plugins-hookify.md: open issues plugins #4897, claude-code #79143, #83769, #77270, #93028; code reading

## History
- 2026-11-16 b66: created from the hookify repo study
