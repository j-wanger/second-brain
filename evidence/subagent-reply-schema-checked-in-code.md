---
name: A subagent tool's reply is checked against a fixed schema in code
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
A subagent called as a tool returns conclusion, evidence, actions taken, confidence and caveats, checked in code: an empty reply is an error, a non-conforming one passes as low confidence with a caveat, and needed facts are required parameters.

## Sources
- sources/repos/anthropics__single-agent-loop-kit.md: examples/support-desk/single_loop/agent.py and 04-as-tool.md: a fact that lives in a free-text brief is a fact the main agent can leave out (unmeasured)

## History
- 2026-11-17 b114: created from the single-agent-loop-kit repo study
