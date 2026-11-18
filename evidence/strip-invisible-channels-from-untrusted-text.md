---
name: Strip channels the reader cannot see from untrusted text
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Before issue or PR text reaches the agent, cap its length (524288 characters, 65000 lines), strip control characters, HTML comments and markdown link titles, which render invisibly but reach the model verbatim, convert XML tags and redact non-allowlisted URLs.

## Sources
- sources/repos/github__gh-aw.md: sanitize_content_core.cjs; read, not run

## History
- 2026-11-17 b128: created from the gh-aw repo study
