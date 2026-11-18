---
name: Judge context handling at the window sizes the agent will run with
aliases: [context-pressure effect, harness gain only at tight windows]
kind: principle
parent: select-changes-with-the-deployed-agent
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a harness change can show parity in a generous setup and its effect only in a hard one; differs: that one varies model strength, this one the context window"}
status: dropped
demoted_to: judge-context-handling-at-tight-windows
---
Applied to a harness's context handling: its gain can appear only under context pressure. Judge it at several window sizes, including the tightest the agent will run with; a wide window can hide it.

## Implementations
- sources/repos/sydches__yuj.md: the paper runs its context-handling package against a baseline with one model at three window sizes on SWE-bench Verified; the measured gains sit on the attached findings

## History
- 2026-11-18 b158: created from the Yuj repo study; judge-harness-changes-on-weaker-models varies model strength, not the window
- 2026-11-18 f-b158: verifier b158 (log 20998): the Yuj Implementations line restated the attached findings' numbers, so one item was stored twice; replaced with a line stating the instance without measured numbers; statement unchanged
- 2026-11-18 c: demoted to technique judge-context-handling-at-tight-windows on select-changes-with-the-deployed-agent: "Judge it at several window sizes, including the tightest the agent will run with" applies "confirm changes by that agent's own runs" (which names "history handling") to context handling; it is phrased "Applied to".
