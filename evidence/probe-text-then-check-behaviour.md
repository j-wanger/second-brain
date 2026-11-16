---
name: Probe constraint text after each context event, then check behaviour
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
After every compaction or clear event, record which exact constraint phrases remain, searching only non-tool messages; afterwards check behaviour on the workspace (file hashes, output format, tool-log audit). The two layers show where text died and whether behaviour followed.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab tasks.py and ContextManager._survival; tool output is excluded because it would inflate survival

## History
- 2026-11-16 b32: created from agent-context-lab
