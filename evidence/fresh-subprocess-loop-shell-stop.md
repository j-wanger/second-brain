---
name: "A loop tool runs each round in a fresh agent process until a shell check says stop"
kind: technique
attached_to:
  - {to: one-unit-per-fresh-session, as: technique}
---
Run each loop round as a fresh agent subprocess with its own context window, pass the prior round's output into the next task through a placeholder, and continue only while a shell condition prints exactly true.

## Sources
- sources/repos/prateekmedia__pi-hooks.md: ralph-loop.ts, the {previous} placeholder and the true check on the condition's stdout; unmeasured

## History
- 2026-11-18 b149: created from the pi-hooks repo study
