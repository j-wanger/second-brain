---
name: Tag each check as a stated rule or an unstated detail
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: checker-sees-intent-not-code, as: technique}
---
Tag each check meaning (a stated business rule, locked) or format (an unstated detail such as an exact status code), and let a format check change only with evidence from the spec.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: agent/precision.py precision layer

## History
- 2026-11-16 b57: created from requirements-as-the-oracle
- 2026-11-19 b170: also attached to checker-sees-intent-not-code as technique (consolidation): a format check changes only on spec evidence, never to fit observed responses, which keeps the oracle tied to intent; kept on measure-checker-on-a-panel too (keep_old changed to true), since the note ties guessed format checks to false failures against correct implementations, the panel accept side
