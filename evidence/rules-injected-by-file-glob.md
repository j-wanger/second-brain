---
name: Inject a rule only when the files in play match its globs
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Inject always-apply rules and root-level rules without globs every time; inject other rules only when files named in the message or context match their globs or regex, and a nested rule only for files under its directory.

## Sources
- sources/repos/continuedev__continue.md: core/llm/rules/getSystemMessageWithRules.ts; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
