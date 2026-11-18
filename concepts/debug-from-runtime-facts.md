---
name: Debug from what the code did, not the model's account of it
aliases: [runtime-trace debugging, execution facts over self-explanation]
kind: pattern
parent: self-correction-needs-external-signal
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: feedback-names-the-failure, type: overlaps, why: "shared: the agent gets concrete failure facts, not a score; differs: here the facts are intermediate runtime values checked piece by piece, not only the failing case"}
  - {to: verbal-reflection-on-failure, type: contrasts, why: "a self-written diagnosis narrates what the model thinks happened; this feeds what actually happened"}
status: dropped
demoted_to: debug-from-runtime-facts
---
Applied to debugging: give the model what the code actually did, such as variable values after each executed block, in pieces it checks one at a time against the intent. Its own explanation narrates what it thinks the code does.

## Implementations
- notes/items/arxiv-org-abs-2402-16906.md: LDB traces one failing visible test, splits execution into basic blocks with values, asks a verdict per block, then regenerates; Python single functions only
- notes/items/gh-floridsleeves-llmdebugger.md: the released LDB code runs the failing test under python -m trace, prints all locals at block boundaries, and regenerates with the per-block verdict conversation in context
- notes/items/arxiv-org-abs-2609-00081.md: CAT pushes a fresh screenshot to the testing agent after every turn, keeping only the latest in history, to fight reasoning that explains away visible evidence (unmeasured)
- sources/repos/augmentcode__augment-swebench-agent.md: the task prompt has the agent run a reproduction script, list 5-7 possible sources, narrow to 1-2, and add logs to check them before writing the fix (unmeasured)

## History
- 2026-11-16 b49: created from LDB; self-correction-needs-external-signal is the general case, this adds runtime facts in checkable pieces
- 2026-11-16 b53: refined with the LDB repo; statement unchanged
- 2026-11-16 f-b53: runtime-trace-beat-no-debugger dropped as a copy of runtime-trace-repair-gain (verifier b53, log 7974); statement unchanged
- 2026-11-17 b74: pdb-tool-raised-strong-models (evidence+ and evidence-: hurt GPT-4o), pdb-no-gain-on-simple-functions (evidence-) and debugger-as-persistent-agent-tool (technique) attached from debug-gym; statement unchanged, since it prescribes what to give, not that it always helps
- 2026-11-17 b79: refined with the CAT web-app testing benchmark; statement unchanged
- 2026-11-17 b115: refined with the Augment SWE-bench agent repo; statement unchanged
- 2026-11-18 c: demoted to technique debug-from-runtime-facts on self-correction-needs-external-signal: 'give the model what the code actually did, such as variable values after each executed block' is a specific outside signal for the debug loop, a case of 'the outside check (tests, environment result) also picks what it learns from'; the parent's own relation calls runtime values 'the outside signal for debugging'.
