---
name: Refuse an analysis agent's answer until it has run code on the data
kind: technique
attached_to:
  - {to: agent-writes-programs-over-tools, as: technique}
---
Have a trace-analysing agent work by writing code against the trace in a persistent sandbox; return code errors as a retry, and reject its final answer until it has executed code at least once.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: recursive_agent.py and rr/tools.py; the design notes say the sandbox is not a security boundary and trusts the model not to write malicious code (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
