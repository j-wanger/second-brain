---
name: Match method and path rules on the decoded, resolved path
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before matching per-secret method and path rules, decode the path once and resolve `//`, `.` and `..`, so an agent cannot reach a denied endpoint through an encoded variant; the first matching rule wins.

## Sources
- sources/repos/antfu__dev-container.md: services/broker/rules.py; a request no rule matches is allowed; read in code, unmeasured

## History
- 2026-11-17 b113: created from the dev-container repository
