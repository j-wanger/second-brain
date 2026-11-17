---
name: Give each mutant an id that survives edits elsewhere
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Hash a mutant's path, the text of its enclosing function, its span relative to that function, the operator and the replacement, so an edit elsewhere in the file keeps its id stable.

## Sources
- notes/items/gh-fallow-rs-fallow.md: mutant ids in id.rs

## History
- 2026-11-16 b57: created from fallow
