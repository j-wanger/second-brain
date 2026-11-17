---
name: A token estimate blind to Chinese kept compaction from firing
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A compaction trigger's len//3 token estimate undercounted Chinese text about 3x, so compaction almost never fired on the real API; the replacement counts one token per CJK character and per 4 ASCII characters.

## Sources
- sources/repos/Qin-sor__agent-context-lab.md: harness/llm.py docstring; the failure is the authors' report, not a measured run count

## History
- 2026-11-17 b102: created from the agent-context-lab repo note
