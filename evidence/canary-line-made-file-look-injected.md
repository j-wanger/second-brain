---
name: A token-emitting canary line made the agent distrust the whole rule file
kind: finding
attached_to:
  - {to: instruction-fights-the-weights, as: evidence+}
---
A canary sentence in a CLAUDE.md asking the agent to emit a token made Claude treat the whole file as an injection and refuse the tested rule too. An anecdote, no rate given.

## Sources
- notes/items/arxiv-org-abs-2611-04367.md: README and code comments of the Zenodo dataset; an @POLICY.md import line likewise had to stay bare

## History
- 2026-11-16 b59: created from the AGENTS.md wording paper
