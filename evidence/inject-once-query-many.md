---
status: dropped
dropped_why: "verifier b81, log 12404: building each agent's memory once per context in a benchmark loop is eval-harness cost amortization, not precompute-before-the-question"
name: Build memory once per context, then ask all its questions
kind: technique
attached_to:
  - {to: precompute-before-the-question, as: technique}
---
Build each agent's memory from a long context once, then ask all of that context's questions, writing results after every query so a rerun resumes from the last one.

## Sources
- notes/items/gh-hust-ai-hyz-memoryagentbench.md: main.py; fits read-only probes only, not runs that change state (the note's inference)

## History
- 2026-11-17 b81: created from the MemoryAgentBench repo
- 2026-11-17 f-b81: dropped (verifier b81, log 12404: building each agent's memory once per context in a benchmark loop is eval-harness cost amortization, not precompute-before-the-question)
