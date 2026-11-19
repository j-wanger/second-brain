---
name: A debugger tool raised strong models on SWE-bench Lite but not GPT-4o
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: mixed}
---
On SWE-bench Lite a pdb tool raised o1-preview from 10.7 to 30.2, o3-mini 8.5 to 22.1 and Claude 3.7 Sonnet 37.2 to 48.4 (52.1 when unlocked after five rewrites); it slightly hurt GPT-4o and GPT-4o-mini.

## Sources
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym, 3 runs, no significance test; o1 and o3-mini baselines unusually low

## History
- 2026-11-17 b74: created from debug-gym
- 2026-11-18 x: attached both for and against self-correction-needs-external-signal; now one mixed attachment (owner ruling: mixed type)
