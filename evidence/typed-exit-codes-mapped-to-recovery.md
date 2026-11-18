---
name: Typed exit codes, each mapped to a recovery step
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give an agent-facing CLI typed exit codes (here 1 to 10) and map each, in the agent's skill, to a recovery action such as retrying after a lock; JSON state goes to stdout, unparsed status to stderr.

## Sources
- sources/repos/github__gh-stack.md: cmd/utils.go exit errors and the skill's exit-code table; read, not run

## History
- 2026-11-17 b128: created from the gh-stack repo study
