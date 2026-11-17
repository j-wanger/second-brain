---
name: Shape long logs by rules that keep every failure
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
  - {to: feedback-names-the-failure, as: technique}
---
Score log lines by level and keep the first and last errors, failures, deduplicated warnings, whole stack traces, summary lines and a context window around each; logs under a minimum line count pass untouched.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: log_compressor.rs, with per-language stack-trace end rules; unmeasured on agent tasks

## History
- 2026-11-16 b60: created from the Headroom repo study
