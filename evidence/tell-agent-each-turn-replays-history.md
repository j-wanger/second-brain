---
name: Tell an analysis agent that every turn replays the whole conversation
kind: technique
attached_to:
  - {to: agent-writes-programs-over-tools, as: technique}
---
Tell a trace-analysis agent to minimize turns, since each replays the full conversation and costs more: batch independent reads in one turn, stop once it has enough, and fan out child calls for traces over about 400k characters.

## Sources
- sources/repos/kayba-ai__agentic-context-engine.md: ace/implementations/rr/prompts.py (unmeasured)

## History
- 2026-11-17 b134: created from the Agentic Context Engine repo study
