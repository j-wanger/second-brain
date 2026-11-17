---
name: Each assert carries a one-line reason
kind: technique
attached_to:
  - {to: behaviour-coverage-against-intent, as: technique}
---
Have the test designer write bare assert lines, each with a one-line description of what it checks, so every check can be traced to the behaviour it covers.

## Sources
- notes/items/gh-huangd1999-agentcoder.md: AgentCoder's designer prompt asks for assert f(x) == y, "description" lines; traceability value unmeasured

## History
- 2026-11-17 b70: created from the AgentCoder repo
