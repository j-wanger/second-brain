---
name: An isolated model pass reviews agent output before writes apply
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Before buffered writes apply, a second model with a security-analyst prompt reviews the agent's output, patch and memory files in a separate job with no write permission or access to the agent's state, answering in one line of JSON booleans.

## Sources
- sources/repos/github__gh-aw.md: threat_detection.md and the architecture doc; read, not run

## History
- 2026-11-17 b128: created from the gh-aw repo study
