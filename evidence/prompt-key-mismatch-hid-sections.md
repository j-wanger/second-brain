---
name: A context-key typo silently dropped prompt sections
kind: finding
attached_to:
  - {to: check-agent-config-in-code, as: evidence+}
---
A key written as is_git_repo but read as in_git_repo kept 5 conditional system-prompt sections from ever loading; fixing it added about 2,000 tokens of guidance. Effect on agent behaviour was not measured.

## Sources
- sources/repos/opendev-to__opendev.md: docs/system-prompt-and-reminder-redesign.md; one observed bug in one codebase, token count approximate

## History
- 2026-11-18 b147: created from the OpenDev repo study
