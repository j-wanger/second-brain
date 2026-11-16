---
name: An exemption must give a reason and suppress something
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Fail an ignore comment that gives no reason, and fail one that suppresses nothing, so every exemption earns its place.

## Sources
- notes/items/gh-tach-org-tach.md: src/checks/ignore_directive.rs; both are options
- notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md: Knip's treatConfigHintsAsErrors fails the run on a stale ignore entry, and each extra production entry carries a reason, TODO ones with an issue

## History
- 2026-11-16 b38: created from tach
- 2026-11-16 b39: Sources line added from the Sentry dead-code talk
