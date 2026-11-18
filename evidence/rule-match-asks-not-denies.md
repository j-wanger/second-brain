---
name: "A command matching a tagged rule raises an ask naming the rule"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Let the user attach command patterns to a rule; a pre-tool hook matching a shell command to one returns a permission ask quoting the rule, never a deny, for a rule that is loaded but ignored.

## Sources
- sources/repos/dripston__seatbelt.md: guard-check.js; the CHANGELOG says quoting a rule proves it loaded, not that it still governs behaviour

## History
- 2026-11-17 b122: created from the seatbelt repo note
