---
name: Retry from the kickoff message when a declared check fails
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After the agent finishes, run each declared shell check; a non-zero exit is failure. Then run a cleanup command, reset the conversation to the kickoff message and run again, up to max_retries. The agent is told nothing of the failure.

## Sources
- notes/items/gh-aaif-goose-goose.md: goose recipe retry, crates/goose/src/agents/retry.rs and state_machine/ops_retry.rs

## History
- 2026-11-17 b75: created from goose
