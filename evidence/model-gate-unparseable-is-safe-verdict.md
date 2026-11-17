---
name: A model gate counts an unparseable verdict as its safe answer
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When a fresh model call gates an automatic action, such as declaring an agent idle, name the safe answer for doubt and count an unparseable verdict as that answer; after 3 consecutive errors, fall back to a plain timeout.

## Sources
- sources/repos/Ark0N__Codeman.md: ai-idle-checker.ts (doubt means WORKING) and ai-plan-checker.ts (unparseable means NOT_PLAN_MODE), each with a cooldown (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
