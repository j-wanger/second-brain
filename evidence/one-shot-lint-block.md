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
