---
name: "Turn confirmed bad runs into regression cases"
aliases: [span to dataset, production failures as regression cases]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: "error-analysis-before-evaluators", type: "overlaps", why: "shared: both start from real traces of what went wrong; differs: that idea reads failures before they become rules, this one keeps the confirmed bad runs themselves as cases to re-run"}
---
Where feasible, turn confirmed bad runs of an agent or LLM app into repeatable cases with expected outcomes grounded in the requirements, and re-run later versions. Keep uncertain observations as candidates; familiar replays alone do not establish broader claims.

## Implementations
- notes/items/gh-arize-ai-phoenix.md: Phoenix copies chosen trace spans into versioned dataset examples linked back to the span, and runs experiments over a pinned dataset version (unmeasured)
- sources/repos/Agile-V__agile_v_skills.md: Agile V turns a recurring failure into a control only after it passes held-out variants of the failure and valid tasks it must not block; the agent may propose but not activate it for its own task (unmeasured)
- sources/repos/BoundaryML__baml.md: every LLM call is recorded and queryable with SQL, and a failing call's raw reply can be replayed through the parser as an offline test (unmeasured)
- sources/repos/jisuzzzz__haechi.md: haechi keeps observed agent failures as evaluation inputs, not rules injected into later sessions, and changes guidance only after a frozen baseline-candidate comparison (unmeasured)
- sources/repos/google-gemini__gemini-cli.md: the behavioral-eval guide asks to observe a failure, write a small eval (2-3 files) that reliably reproduces it, change the prompt or tool, then confirm it passes, since a fresh eval often asserts behaviour already there (unmeasured)
- sources/web/anthropic-com-engineering-demystifying-evals-for-ai-agents.md: Anthropic's eval guide says 20-50 simple tasks drawn from real failures (bug tracker, support queue) is a great start, small samples sufficing while effects are large, and to test both directions since one-sided evals create one-sided optimization (unmeasured)

## History
- 2026-11-17 f-b68: created (verifier b68, missed item at log 10541): b68's store_gap said no idea states that failed production runs should become regression cases, which makes the outcome new
- 2026-11-17 b81: fix-adds-nearby-counterexamples and approved-observation-to-regression-case (technique) attached from Alibaba's skill-up; statement unchanged
- 2026-11-17 b87: refined with the Agile V skills repo note; statement unchanged
- 2026-11-17 b90: refined with the BAML repo; statement unchanged
- 2026-11-17 b120: distill-cases-from-traces (technique) attached from the agent-eval repo study; statement unchanged
- 2026-11-17 b134: refined with the haechi repo study; statement unchanged
- 2026-11-24 b182: refined with the Gemini CLI repo study; statement unchanged
- 2026-11-24 b184: refined with Anthropic's agent-eval guide; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md); relation why (to error-analysis-before-evaluators) revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); Atlas recording at the evaluation theme closeout.
