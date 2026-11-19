---
name: Shape long logs by rules that keep every failure
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Score log lines by level and keep the first and last errors, failures, deduplicated warnings, whole stack traces, summary lines and a context window around each; logs under a minimum line count pass untouched.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: log_compressor.rs, with per-language stack-trace end rules; unmeasured on agent tasks

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to feedback-names-the-failure (consolidation): log shaping keeps the errors, failures and stack traces of one check's output so the failure is named; per-call output, not standing context
- 2026-11-19 f-b169: verifier b169 (log 22682): moved from feedback-names-the-failure to reduce-bulky-input-before-the-model-reads-it (technique): a generic log compressor keeping errors and edges
