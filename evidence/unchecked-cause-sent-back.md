---
name: Send back a final reply whose stated cause no tool result checked
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A broad regex pre-filter for causal or hand-off wording decides whether to ask a judge if the final reply states a cause no tool result checked; if so, one follow-up turn: verify it with tools or say it is unverified.

## Sources
- sources/repos/DevMortimer__pi-warden.md: src/cause.ts and docs/guards.md

## History
- 2026-11-17 b91: created from the pi-warden repository
