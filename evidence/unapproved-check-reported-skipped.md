---
name: A check the user did not approve is reported skipped, never passed
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A model's request to run a local check is not consent: each check runs only after per-call user approval while workspace and check still match; a decline, timeout, unsupported client or changed workspace reports it skipped, never passed.

## Sources
- sources/repos/MykytaStel__repopilot.md: v0.25 MCP verification consent design and verification_consent.rs (unmeasured)

## History
- 2026-11-17 b99: created from the RepoPilot repo study
