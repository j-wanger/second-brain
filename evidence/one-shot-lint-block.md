---
name: Deliver lint findings by blocking the next edit once
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
After tests pass, block the agent's next edit once with the lint findings as the reason, then set a flag so the same findings do not block again.

## Sources
- notes/items/gh-nizos-tdd-guard.md: checkLintNotification in processHookData.ts (unmeasured)

## History
- 2026-11-16 b53: created from TDD Guard
- 2026-11-18 b144: Sources line from the TDD Guard repo
- 2026-11-18 f-b144: nizos__tdd-guard line removed (verifier b144, log 19495): the b53 note line already cites the lint check; a paper and its own repo, or a second study of one repository, is not a second source
