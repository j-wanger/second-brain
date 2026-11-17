---
name: Retry from the kickoff message when a declared check fails
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After the agent finishes, run each declared shell check; a non-zero exit is failure. Then run a cleanup command, reset the conversation to the kickoff message and run again, up to max_retries. The agent is told nothing of the failure.

## Sources
- notes/items/gh-aaif-goose-goose.md: goose recipe retry, crates/goose/src/agents/retry.rs and state_machine/ops_retry.rs
- sources/repos/aaif-goose__goose.md: the repo study again; ops_retry.rs runs the success checks with a timeout, an optional on_failure command, then resets the conversation

## History
- 2026-11-17 b75: created from goose
- 2026-11-17 b109: Sources line from the goose repo study
