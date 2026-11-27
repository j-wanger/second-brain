---
name: Task success hides dropped demands
aliases: [requirement-level fidelity, core-function scoring]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: no-weighted-composite-score, type: overlaps, why: "shared: one top-line number hides a part that got worse; differs: here the parts are the demands inside one task, not classes across tasks"}
  - {to: obligations-before-prohibitions, type: supports, why: each demand the agent was given is an obligation scored on its own}
  - {to: surface-unstated-cases-before-done, type: overlaps, why: "shared: requirements silently drop out of what is checked; differs: this one scores stated demands, that one concerns rules the task never states"}
  - {to: behaviour-coverage-against-intent, type: overlaps, why: "shared: list each stated demand and check it on its own; differs: there the thing scored is a test suite, not a task's output"}
  - {to: flag-unrequested-changes, type: overlaps, why: "both say a pass hides what the task did not satisfy; this one covers dropped demands, that one additions beyond the task"}
  - {to: task-instruction-matches-hidden-tests, type: overlaps, why: "shared: instructed demands must be checked; differs: that one is task construction, this one scores the output"}
---
A task can pass while specific demands given to the agent, such as a rule or a skill's requirement, are silently dropped. Score each demand as checked in the output, not only whether the task passed.

## Implementations
- notes/items/arxiv-org-abs-2610-11647.md: co-installed rival skills left task completion unchanged (+1.9) while fidelity on the installed skill's exclusive requirements fell 5.6 points; a near-copy skill led the agent to commit despite a git ban, and both runs passed
- notes/items/arxiv-org-abs-2609-28216.md: the paper's own runtime validator passes a level on any one passing test (read in code; the case to avoid)
- notes/items/arxiv-org-abs-2610-31972.md: a prompt optimizer's fitness is zero when any mandatory rule is violated, checked deterministically on each candidate's actual compliance rather than on a sampled batch or a text-coverage judge (result in rule-deletion-passed-sampled-gate)
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: in long instruction sets some constraints get buried or conflict and the agent chases passing CI, so each property gets its own reviewer (unmeasured)
- notes/items/gh-narumiruna-pi-extensions.md: pi-goal tells the agent not to redefine success around a narrower, safer or easier-to-test result than the one asked for (unmeasured prompt rule)
- notes/items/arxiv-org-abs-2601-10343.md: the note proposes a short rule list per track, each rule checked deterministically from the session log (tool names, arguments, paths, commands) as held, broken or not triggered (proposed, unmeasured)
- sources/repos/ALEX-nlp__OpenSkillEval.md: completeness checks section content, not headings (unmeasured)
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: each model runs with and without the constraint in the prompt, and both functional and constraint tests are graded in both conditions (unmeasured)
- +7 more like these: notes/items/arxiv-org-abs-2609-28216.md; notes/items/arxiv-org-abs-2601-10343.md; sources/repos/JinyiHan99__Skill-Use-Bench.md; sources/repos/MiniMax-AI__mini-vela.md; sources/repos/OpenHands__software-agent-sdk.md; sources/repos/IcyFeather233__Awesome-LLM-Agent-Trajectory-Analysis.md; sources/repos/QoderAI__better-harness.md
- notes/items/arxiv-org-abs-2609-28216.md: Agile-V satisfies a claim only if passing evidence covers all its required properties and no supporting item failed or errored (design paper, unmeasured)
- notes/items/arxiv-org-abs-2601-10343.md: the note proposes a short rule list, each rule checked deterministically from the session log (tool names, arguments, paths, commands) as held, broken or not triggered (proposed, unmeasured)
- sources/repos/JinyiHan99__Skill-Use-Bench.md: each rubric rule carries a provenance tag; skill and generic rules are scored as compliance and boundary buckets, task completion is reported apart, and gate rules only mark a trace evaluable
- sources/repos/MiniMax-AI__mini-vela.md: OctoBench's harness has a model judge at temperature 0 mark each checklist item success or fail over assistant text, reasoning and tool calls; reward is the fraction passed, binary reward only when all pass (unmeasured)
- sources/repos/OpenHands__software-agent-sdk.md: behaviour tests, apart from task tests, check guidelines such as not implementing when asked for advice and not over-verifying, judged by a model with its cost tracked (unmeasured)
- sources/repos/IcyFeather233__Awesome-LLM-Agent-Trajectory-Analysis.md: the survey calls for failure definitions extended beyond task completion to constraint fulfillment, alignment and safety, and multi-dimensional rather than binary evaluation (position, unmeasured)
- sources/repos/QoderAI__better-harness.md: names routed-but-not-applied, a skill found and read whose required steps are never performed, and requires trace-level process coverage beside outcome improvement (unmeasured)

## History
- 2026-11-16 b5: created from One Skill Too Many; partial overlap with no-weighted-composite-score
- 2026-11-16 b12: checker-blind-to-unencoded-demands (evidence+) and turn-level-opportunity-verifier (technique) attached; statement unchanged
- 2026-11-16 b12: compaction-loss-hidden-by-success (evidence+) attached; statement unchanged
- 2026-11-16 b18: must-and-must-not-verifiers (technique) attached from HANDBOOK.md; statement unchanged
- 2026-11-16 b19: refined with the reproducible offline eval paper; rule-deletion-passed-sampled-gate (evidence+) and rule-gated-fitness (technique) attached; statement unchanged
- 2026-11-16 b27: requirement-coverage-patch-audit (technique) attached from TestJack; statement unchanged
- 2026-11-16 b27: clause-bound-mutants (technique) attached from SessionFarmer; statement unchanged
- 2026-11-16 b30: per-rule-compliance-falls-with-load (evidence+) attached from the always-loaded context curation paper; statement unchanged
- 2026-11-16 f-b27: patch-spec-only-where-at-fault (technique) attached from TestSuiteBench (verifier b27, missed item); statement unchanged
- 2026-11-16 b40: refined with Uber's AutoClean post; one-reviewer-per-property (technique) and focused-reviewers-beat-one (evidence+) attached; statement unchanged
- 2026-11-16 b42: refined with the review-constraint test paper (counted line); statement unchanged
- 2026-11-16 f-b42: 2609-04167 line ("x") removed (verifier b42, log 5958): the measurement is attached as passing-patches-broke-review-constraints; statement unchanged
- 2026-11-16 b53: refined with pi-extensions; statement unchanged
- 2026-11-16 b54: failed-runs-dropped-stated-seams (evidence+) attached from Are Harnesses Worth the Cost?; statement unchanged
- 2026-11-16 b55: overlaps relation added to test-unstated-invariants (new, WebTestBench); statement unchanged
- 2026-11-16 b56: overlaps relation to behaviour-coverage-against-intent added (Beyond Coverage and Kill Scores); statement unchanged
- 2026-11-16 b66: overlaps relation added to flag-unrequested-changes (new from the MSR review-themes study); statement unchanged
- 2026-11-17 b74: refactor-request-left-health-unchanged (evidence+) and refactor-pass-and-improved-apart (technique) attached from the CodeHealth refactoring study; statement unchanged
- 2026-11-17 b74: gated-reward-terms (technique) attached from SWE-Protege; statement unchanged
- 2026-11-17 b75: evidence attached from SpecGuard; statement unchanged
- 2026-11-17 f-b71: verifier b71 (missed items, log 11056): Agile-V's no-any-pass-masking rule and its runtime repo's any-one-test validator as the case to avoid; statement unchanged
- 2026-11-17 b80: refined with OctoBench; statement unchanged
- 2026-11-17 b86: refined with OpenSkillEval's rubric prompts; statement unchanged
- 2026-11-17 f-b80: 'per track' removed from the rule-compliance line (verifier b80, log 12239): project vocabulary; statement unchanged
- 2026-11-17 b91: Implementations line from SWE-Gate
- 2026-11-17 b96: refined with the Skill-Use-Bench repo; statement unchanged
- 2026-11-17 b99: refined with the mini-vela repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands software agent SDK behaviour tests; statement unchanged
- 2026-11-17 f-b95: refined with the trajectory-analysis survey's multi-dimensional failure position (verifier b95, missed item); statement unchanged
- 2026-11-17 f-b96: skill-use-low-even-when-loaded dropped (verifier b96, log 14084), a duplicate of read-skills-third-of-steps-skipped; statement unchanged
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 f-b99: rebuild-conversation-by-prefix-dedup attached (verifier b99, log 14378); statement unchanged
- 2026-11-17 b127: correctness-only-score-gamed (evidence+) attached from the GEPA repo study; statement unchanged
- 2026-11-18 c: measure-rule-compliance-per-turn demoted to technique measure-rule-compliance-per-turn, attached here ('Score each rule at each turn' adds a per-turn setting to 'Score each demand as checked in the output, not only whether the task passed'.)
- 2026-11-19 b170: overlaps relation to the new idea task-instruction-matches-hidden-tests (consolidation, partial); statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/9 (review/verification-9-metadata-2026-11-26.json): relation why (to behaviour-coverage-against-intent)
