---
name: Show files in a labelled window and inject the agent's state after every action
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Show a file in a fixed window that states the path, total line count, lines omitted above and below, and line numbers; after every action, inject the open file and working directory into the next observation.

## Sources
- notes/items/gh-swe-agent-swe-agent.md: tools/windowed and the state_command; the 100-line window is file-window-size-ablation

## History
- 2026-11-16 b60: created from the SWE-agent repo study
