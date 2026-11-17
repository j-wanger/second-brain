---
name: A hook manager's shim passes when its binary is missing
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Read in code, a git hook manager's shim prints a warning and exits 0 when it cannot find its binary, so every hook fails open by default; it blocks only when an opt-in assert setting is on.

## Sources
- notes/items/gh-evilmartians-lefthook.md: internal/templates/hook.tmpl; assert_lefthook_installed is the opt-in

## History
- 2026-11-16 b45: created from the lefthook study
