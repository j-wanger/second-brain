---
name: Warming the language server cut one task's turns and tokens
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Opening every source file before an episode so a language server's cross-file references were complete cut one task from 26 turns and 9.4k tokens to 7 turns and 5.4k, at about 15 s per episode.

## Sources
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: the repo's paper; one task (to_native_string), arm B

## History
- 2026-11-17 f-b102: created (verifier b102, log 14686): moved off the language-server-silently-partial Sources line; the measured result of the warm-language-server-inline-hits technique
