---
name: Performance budgets ratchet and resist quiet loosening
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Set each performance budget to observed time times 1.30, capped at 120_000 ms, and refuse any increase over a 0.10 fraction of the old budget unless an explicit allow flag is passed, so agents cannot quietly loosen it.

## Sources
- sources/repos/wilsonzlin__fastrender.md: xtask/src/update_pageset_guardrails_budgets.rs; unmeasured

## History
- 2026-11-18 b163: created from the FastRender repo study; a budget the judged agent cannot quietly loosen
