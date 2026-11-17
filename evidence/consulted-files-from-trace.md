---
name: Check from the trace which expected files the agent read
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
A deterministic judge pulls Read and Grep calls from the agent's event trace and scores coverage of the case's expected files, by path-boundary suffix match with a default threshold of 0.8.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: agent_eval/judges/process/consulted_docs.py

## History
- 2026-11-16 b45: created from the agent-eval-harness study
