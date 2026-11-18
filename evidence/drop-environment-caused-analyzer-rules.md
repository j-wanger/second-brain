---
name: Drop analyzer rules that fire from a missing environment
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
When scanning agent code offline at scale without installing each repository's dependencies, exclude analyzer rules that fire because the environment is missing, such as import-error and no-name-in-module, so they do not inflate issue counts.

## Sources
- sources/repos/yueyueL__tech-debt-ai-coding.md: src/config/blocked_rules.py blocks these Pylint rules as frequent false positives when dependencies are not installed and no project-aware type checker runs

## History
- 2026-11-18 b165: created from the AI-commit technical-debt replication package
