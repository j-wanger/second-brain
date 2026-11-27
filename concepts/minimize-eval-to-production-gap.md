---
name: "Check how an eval differs from production, since a tested agent may act differently"
aliases: [eval awareness, neutral harness names]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "select-changes-with-the-deployed-agent", type: "overlaps", why: "shared: an eval result may not hold beyond the setup tested; differs: this one checks production differences, including cues that can tell the agent it is being tested"}
---
An agent that can tell it is in an evaluation may behave differently, so a score can misstate production behaviour. Check important production differences; removing harness cues may reduce cues; its source shows no measured behaviour benefit.

## Implementations
- sources/repos/harbor-framework__harbor.md: Harbor renamed its branded paths, environment variables, generated agent instructions and identities, and tool directories to neutral names (unmeasured)
- bound: sources/repos/harbor-framework__harbor.md: the source expects a capable model can probably tell it is being evaluated either way, so neutral naming narrows the gap without closing it
- sources/repos/preferencemodel__terminal-bench-4-karotte-port.md: the eval system prompt says the agent runs in a fully automated evaluation with no human and must never ask for permission or input, an instruction that marks the harness (the case to avoid, unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, missed Harbor item 16): the eval-awareness point the resolver said would ride on the phase-scoped-network line was never recorded, and no held idea covers it
- 2026-11-18 b149: refined with the Terminal-Bench Karotte port repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); relation why (to select-changes-with-the-deployed-agent) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
