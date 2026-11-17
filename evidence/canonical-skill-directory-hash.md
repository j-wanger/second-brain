---
name: "Walk a skill directory in sorted, safe order before hashing it"
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Walk a skill or context directory in sorted order, refusing symlink cycles and non-regular files, redacting secrets from text files and replacing each binary with its sha256. One scanner builds an upload this way; hashing it is untested.

## Sources
- notes/items/gh-snyk-agent-scan.md: skill_client.py walks and redacts for upload to a backend; the note proposes hashing the same walk; not run

## History
- 2026-11-16 b69: created from Snyk Agent Scan
- 2026-11-17 f-b69: statement and name reworded (verifier b69, log 10676): Snyk's walk builds a redacted dump for upload, not a directory hash; hashing the walk is the note's proposal
