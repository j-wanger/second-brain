---
name: Read sandbox denials as contamination evidence
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Record every action the sandbox denies, and flag an eval run as contaminated when its log shows denied reads of the grader's folder or hidden answers: a deterministic signal, not a command scan.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: sandbox-runtime records denied actions (on macOS from the system sandbox log); the contamination use is the note's inference
- notes/items/gh-anthropics-sandbox-runtime.md: each kernel deny carries an encoded command id and session suffix, and the streamed deny log attributes every violation to its command
- notes/items/gh-openai-codex.md: limit: Codex detects denials by a heuristic of exit codes, keywords and SIGSYS, its own comment says so, so such a log is not the deterministic signal this needs

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from sandbox-runtime
- 2026-11-16 f-b22: Sources line from Codex as a limit, moved from bound-eval-sandbox-by-information (verifier b22, log 2801)
