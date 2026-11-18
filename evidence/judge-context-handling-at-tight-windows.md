---
name: "Judge context handling at the window sizes the agent will run with"
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Its gain can appear only under context pressure. Judge it at several window sizes, including the tightest the agent will run with; a wide window can hide it.

## Sources
- sources/repos/sydches__yuj.md: the paper runs its context-handling package against a baseline with one model at three window sizes on SWE-bench Verified; the measured gains sit on the attached findings

## History
- 2026-11-18 c: demoted from idea judge-context-handling-at-tight-windows: "Judge it at several window sizes, including the tightest the agent will run with" applies "confirm changes by that agent's own runs" (which names "history handling") to context handling; it is phrased "Applied to".
