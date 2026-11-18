---
name: Judge context handling at the window sizes the agent will run with
aliases: [context-pressure effect, harness gain only at tight windows]
kind: principle
parent: select-changes-with-the-deployed-agent
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: judge-harness-changes-on-weaker-models, type: overlaps, why: "shared: a harness change can show parity in a generous setup and its effect only in a hard one; differs: that one varies model strength, this one the context window"}
---
Applied to a harness's context handling: its gain can appear only under context pressure. Judge it at several window sizes, including the tightest the agent will run with; a wide window can hide it.

## Implementations
- sources/repos/sydches__yuj.md: the paper's table runs one model at 20,480, 43,008 and 262,144 tokens on SWE-bench Verified, so the package's gain is seen shrinking from 43 to 72 resolves down to 102 vs 101

## History
- 2026-11-18 b158: created from the Yuj repo study; judge-harness-changes-on-weaker-models varies model strength, not the window
