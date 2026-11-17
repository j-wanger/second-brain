---
name: "Hash a skill directory by a sorted, safe walk"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Hash a skill or context directory by walking it in sorted order, refusing symlink cycles and non-regular files, redacting secrets from text files, and replacing each binary file with its sha256.

## Sources
- notes/items/gh-snyk-agent-scan.md: skill_client.py; not run

## History
- 2026-11-16 b69: created from Snyk Agent Scan
