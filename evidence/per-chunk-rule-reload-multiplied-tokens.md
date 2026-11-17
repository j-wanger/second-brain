---
name: Reloading shared rules in every chunk call multiplied token use
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On one input, a chunked 7-call path used 610K tokens against 134K for a single call at reported equal quality; the cost came from reloading the rulebook, diagnosis and system prompt in every chunk call.

## Sources
- sources/repos/KenSuh__open-agent-harness.md: a vendored third-party writing skill's design notes; one text, equal quality not quantified

## History
- 2026-11-17 b97: created from the open-agent-harness repo study
