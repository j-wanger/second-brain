---
name: Read private match values from a local file at scan time
aliases: [pattern provider]
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
A scanner runs a provider command at scan time that reads the real private values from a local file and emits them as escaped patterns, so it matches them without copying them into the repo or its config.

## Sources
- notes/items/gh-awslabs-git-secrets.md: git-secrets' secrets.providers and --aws-provider, which reads the local credentials file; proposed as a fix for committed digests of private words (unmeasured)

## History
- 2026-11-16 b9: created from the git-secrets note
