---
name: Credential scan by token prefix with a length floor
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Scan for credentials by known token prefixes, each followed by four or more token characters, plus PEM-block, key-assignment and Bearer regexes and secret filename globs, with an allowlist for example, sample and template files.

## Sources
- notes/items/gh-redhat-community-ai-tools-harness-eval.md: 16 prefixes and 13 filename globs; bare prefixes without a length floor would flag prose and fixtures (inferred, not measured)

## History
- 2026-11-16 b47: created from the harness-eval study
