---
name: Tool-layer fixes helped a weak model, a strong one stayed at parity
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Tool-layer fixes aimed at measured waste classes cut turns 21%, tool calls 29% and wall time 23%, with errors to zero, on a weak open model; a strong model stayed at parity.

## Sources
- sources/repos/NousResearch__hermes-agent.md: toolperf_abeval, 108 runs, 2 models, 9 trap tasks, 3 reps; the authors call success-rate deltas at n=3 noise

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
