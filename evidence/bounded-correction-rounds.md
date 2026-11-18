---
name: Return check errors to the same session for a fixed number of rounds
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a model's structured output fails a check, send the errors back to the same session as a correction, at most 2 rounds, and have the tool deliver any unread material into the next round.

## Sources
- notes/items/gh-openqodex-openqodex.md: correction rounds in one pre-push reviewer; read, not run
- notes/items/gh-kkkkhazix-agent-autoloop.md: worker/worker.ts conclude, REPAIRS = 2; resumes the session with "rewrite only your last message", the reader naming the exact problem; after two fails it keeps the first-line outcome and notifies
- notes/items/simonwillison-net-2026-oct-13-geoffrey-huntley.md: the note's proposal, after Huntley: keep a reviewer's verdict grammar strict and on a miss send one corrective prompt with the exact required line to the same session; whether the session continues cheaply is unverified
- sources/repos/alibaba__skill-up.md: a judge reply failing the output contract is retried once with the validation error and the same contract

## History
- 2026-11-16 b14: created from OpenQodex
- 2026-11-16 b37: Sources line from agent-autoloop
- 2026-11-16 f-b61: Sources line moved here from the dropped re-ask-strict-verdict-once (verifier b61, log 9481); statement unchanged
- 2026-11-17 b112: Sources line from the skill-up repo study
