---
name: "Debug from what the code did, not the model's account of it"
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea debug-from-runtime-facts, its lines kept verbatim"
---
Give the model what the code actually did, such as variable values after each executed block, in pieces it checks one at a time against the intent. Its own explanation narrates what it thinks the code does.

## Sources

- notes/items/arxiv-org-abs-2402-16906.md: LDB traces one failing visible test, splits execution into basic blocks with values, asks a verdict per block, then regenerates; Python single functions only
- notes/items/gh-floridsleeves-llmdebugger.md: the released LDB code runs the failing test under python -m trace, prints all locals at block boundaries, and regenerates with the per-block verdict conversation in context
- notes/items/arxiv-org-abs-2609-00081.md: CAT pushes a fresh screenshot to the testing agent after every turn, keeping only the latest in history, to fight reasoning that explains away visible evidence (unmeasured)
- sources/repos/augmentcode__augment-swebench-agent.md: the task prompt has the agent run a reproduction script, list 5-7 possible sources, narrow to 1-2, and add logs to check them before writing the fix (unmeasured)
## History
- 2026-11-18 c: demoted from idea debug-from-runtime-facts: 'give the model what the code actually did, such as variable values after each executed block' is a specific outside signal for the debug loop, a case of 'the outside check (tests, environment result) also picks what it learns from'; the parent's own relation calls runtime values 'the outside signal for debugging'.
