---
name: Extract instruction bullets as rule ids that test cases claim
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Extract rules by code: each instruction-file bullet of three or more words outside code fences is a rule with a slug id, as is each hook event and matcher; each test case declares the rule ids it covers.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: tools/config-coverage.mjs (rulesFromMarkdown) and covers.yaml sidecars

## History
- 2026-11-16 b37: created from config-drift-checker
