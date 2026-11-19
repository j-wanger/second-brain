---
name: Make an eval look like production, since an agent that knows it is tested may act differently
aliases: [eval awareness, neutral harness names]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: an eval result holds only for the setup the agent will really run in; differs: this one removes cues that tell the agent it is being tested"}
---
An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Remove cues that mark the harness, such as branded paths, variables, instructions and tool names.

## Implementations
- sources/repos/harbor-framework__harbor.md: Harbor renamed its branded paths, environment variables, generated agent instructions and identities, and tool directories to neutral names (unmeasured)
- bound: sources/repos/harbor-framework__harbor.md: the source expects a capable model can probably tell it is being evaluated either way, so neutral naming narrows the gap without closing it
- sources/repos/preferencemodel__terminal-bench-4-karotte-port.md: the eval system prompt says the agent runs in a fully automated evaluation with no human and must never ask for permission or input, an instruction that marks the harness (the case to avoid, unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, missed Harbor item 16): the eval-awareness point the resolver said would ride on the phase-scoped-network line was never recorded, and no held idea covers it
- 2026-11-18 b149: refined with the Terminal-Bench Karotte port repo study; statement unchanged
