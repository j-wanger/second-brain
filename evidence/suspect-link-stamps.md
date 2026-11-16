---
name: A link stores its parent's hash and turns suspect when the parent changes
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
A link records a hash of its parent's text when made. If the parent changes, the validator reports the link suspect until someone clears it; a hash stored at review makes a later edit show as unreviewed.

## Sources
- notes/items/gh-doorstop-dev-doorstop.md: Item.stamp() in core/item.py; read, not run

## History
- 2026-11-16 b36: created from the Doorstop note
