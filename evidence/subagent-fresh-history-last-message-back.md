---
name: Sub-agent starts with only its prompt; its last message returns
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Run a sub-agent in a fresh history holding only its prompt, under the parent's system message plus its own; return only its last message to the parent, wrapped with a completed or failed status tag.

## Sources
- sources/repos/continuedev__continue.md: extensions/cli/src/subagent/executor.ts and tools/subagent.ts; all tools are allowed to the sub-agent for now; unmeasured

## History
- 2026-11-17 b120: created from the Continue repo study
