---
name: An unresolvable cross-action placeholder is left in place and logged
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Resolve references between recorded actions at apply time; leave a placeholder that cannot be resolved as-is and log it, so the action fails with an error a human can read instead of silently posting mangled text.

## Sources
- sources/repos/mozilla__bugbug.md: docs/hackbot/actions.md and resolve_placeholders in actions_applier.py; unmeasured

## History
- 2026-11-18 b143: created from the bugbug repo study
