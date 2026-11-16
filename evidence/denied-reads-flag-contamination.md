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

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from sandbox-runtime
