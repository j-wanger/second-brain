---
name: Exempt retrieval output from collapse, up to a cap
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When compressing history, collapse older tool responses to 2048-byte snippets but keep retrieval outputs (file reads, grep, glob) whole up to 64 KB in total; the 3 most recent tool turns stay at full fidelity.

## Sources
- sources/repos/google-gemini__gemini-cli.md: chatCompressionService.ts constants RECENT_TURNS_PROTECTED, COLLAPSED_FUNCTION_RESPONSE_MAX_BYTES and MAX_EXEMPT_RETRIEVAL_HISTORY_BYTES; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
