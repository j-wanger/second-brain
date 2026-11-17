---
name: Restart the agent on log silence or on context-limit error strings
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
A supervisor restarts an agent pane after 120 s with no new log line, or on log strings for context-limit errors, a JSON parse error or shutdown. A silence-based restart also trips on a quiet test run.

## Sources
- notes/items/ghuntley-com-ralph.md: Ralph sup supervisor, src/main.rs

## History
- 2026-11-16 b62: created, from Huntley's Ralph post and repo
