---
name: Claimed self-improvements rest on checked evidence
aliases: [success filter for learned memory]
kind: principle
parent: independent-verifier
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: verbal-reflection-on-failure, type: supports, why: bounds when reflection helps}
  - {to: induce-routines-from-successes, type: supports, why: induction is only as good as its success label}
  - {to: finetune-on-agent-trajectories, type: contrasts, why: "a student fine-tuned on weakly checked teacher runs did about as well, at small scale; this idea covers an agent learning from its own runs"}
---
When an agent revises or learns from its own runs, ground any claimed verified improvement in checked evidence. Keep useful failures and hypotheses labelled with their status; required independent acceptance still applies.

## Implementations
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion ablation; reflecting without tests scored below no reflection at all
- notes/items/arxiv-org-abs-2409-07429.md: AWM learns workflows only from runs an LLM judge marks successful; wrong labels poison memory
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet curator grades its own answers with no oracle; wrong heuristics spread to nearby problems
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study; adding every run to memory scored below never adding, strict outcome gate best
- notes/items/arxiv-org-abs-2507-00014.md: SWE-Bench-CL stores failed attempts unfiltered; memory on par or worse (weak, confounded harness)
- notes/items/arxiv-org-abs-2508-06433.md: Memp validation update stores only reward-1 runs; reflect lets an LLM rewrite a procedure after failure with no check (the case to avoid)
- notes/items/arxiv-org-abs-2606-04329.md: MPBench false-precedent class: a saved 'we always do X' from a wrong run poisons later runs with no attacker, the honest version of an ungated write
- notes/items/anthropic-com-engineering-building-effective-agents.md: use an evaluator-optimizer loop only when feedback demonstrably improves output and the evaluator can give meaningful feedback (unmeasured)
- +8 more like these: notes/items/arxiv-org-abs-2608-03392.md (signal conversion amplifies errors); notes/items/arxiv-org-abs-2604-04323.md (refinement adds no new knowledge, unmeasured); notes/items/gh-carlrannaberg-claudekit.md (self-review gates on the agent's own report; avoid); notes/items/gh-msr-orchard-execcritic.md (hidden-test CHECK never ends repair, unmeasured); notes/items/gh-kayba-ai-agentic-context-engine.md (avoid); notes/items/arxiv-org-abs-2607-10113.md (verifier quality decides what RL learns); notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md (engineer verification tools, unmeasured); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (signal free of irrelevant reds, unmeasured)
- notes/items/arxiv-org-abs-2304-05128.md: few-shot self-debugging repairs its first attempt from execution results; most gain comes from running visible tests
- +9 more like these: notes/items/arxiv-org-abs-2608-03392.md (signal conversion amplifies errors); notes/items/arxiv-org-abs-2604-04323.md (refinement adds no new knowledge, unmeasured); notes/items/gh-carlrannaberg-claudekit.md (self-review gates on the agent's own report; avoid); notes/items/gh-msr-orchard-execcritic.md (hidden-test CHECK never ends repair, unmeasured); notes/items/gh-kayba-ai-agentic-context-engine.md (avoid); notes/items/arxiv-org-abs-2607-10113.md (verifier quality decides what RL learns); notes/items/builders-ramp-com-post-why-we-built-our-background-agent.md (engineer verification tools, unmeasured); notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md, notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md (signal free of irrelevant reds, unmeasured); notes/items/arxiv-org-abs-2507-18755.md (Meta's test-failure repair agent gets test results and static analysis after each edit; test feedback gives most of the lift)
- notes/items/anthropic-com-engineering-claude-code-best-practices.md: a pass/fail check lets the agent close its own loop, on a strictness ladder: prompt, a separate model checking a condition each turn, a stop hook, a fresh reviewer (vendor judgement, unmeasured)
- notes/items/arxiv-org-abs-2602-21611.md: decide which memory lessons survive by a deterministic graded outcome, not by an extractor grading its own success (unmeasured)
- notes/items/ghuntley-com-ralph.md: the Ralph loop gets back pressure from per-unit tests after each change, type checkers and static analysers; per-unit tests alone miss cross-cutting tests (the note's caution)
- notes/items/gh-gersteinlab-locagent.md: LocAgent sends a fixed message asking the model to check dependencies, rerank and finish whenever it stops; a reminder with no outside check, never ablated (unmeasured)
- notes/items/arxiv-org-abs-2503-09089.md: the LocAgent paper's fixed 'verify, check dependencies, then finish' message on a reply without a tool call is never ablated, so its value is unmeasured
- notes/items/arxiv-org-abs-2607-13104.md: the survey's update rule keeps a self-edited scaffold patch only if a verifier (tests, regression suite, safety checks) accepts it, else the old scaffold stays (unmeasured)
- notes/items/arxiv-org-abs-2603-25764.md: outcomes were bimodal and two generic re-prompts did nothing, so re-running an agent on an unchanged brief mostly repeats the miss; a resume hands over the failing check output, not a nudge (inferred, untested by the paper)
- notes/items/gh-langchain-ai-langmem.md: LangMem's prompt optimizers return every rewrite with no rerun or comparison against the old prompt, and no test checks that optimizing helps (the case to avoid)
- notes/items/arxiv-org-abs-2503-14713.md: in TestForge's action log, edit and run-tests actions dominate and navigation is rare and early; the authors infer the edit-run loop matters more than dependency analysis (unmeasured)
- notes/items/arxiv-org-abs-2604-03515.md: Aider's inner loop re-prompts with lint and test errors up to max_reflections, a deterministic generate-test-repair loop with no second agent
- sources/repos/KangsanKim07__MemoryTransferLearning.md: with no ground truth, runs are labelled success or failure for memory writing by a strict model judge told to distrust agent claims and default to FAIL when unsure (unmeasured)
- sources/repos/LeapLabTHU__Absolute-Zero-Reasoner.md: Absolute Zero Reasoner, one model proposes and solves code tasks; a Python executor validates the tasks and checks the solutions, with no curated data
- sources/repos/YiboWANG214__ProjectTest.md: ProjectTest runs the generated tests under coverage and sends the raw test output back in the same conversation for one fix round, asking for the whole fixed test file (unmeasured in the repo)
- sources/repos/agentsmd__agents.md.md: listing tests and lint in the instruction file has the agent run them and fix failures before finishing (spec claim, unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: a skill self-improvement loop changes one thing per round, reverts any round that regresses and stops at a round bound, handing back to a human (unmeasured)
- sources/repos/thomasjoshi__agents-never-forget.md: the SWE-Bench-CL code prefixes each stored attempt as a successful or failed solution by its test outcome, so retrieval sees the label (unmeasured)
- sources/repos/zorazrw__agent-workflow-memory.md: in the code, the Mind2Web online path re-induces workflows from every past result with no success filter, unlike the judge-gated WebArena path (the case to avoid, unmeasured)

## History
- 2026-11-15 b1: created from Reflexion; widened with AWM from revising to learning across runs (bad labels corrupt stored lessons); further evidence from Dynamic Cheatsheet, the memory-management study (cleanest: four agents) and SWE-Bench-CL (weak)
- 2026-11-15 b2: refined with Memp; statement unchanged; another reward-gated store, and an unchecked LLM rewrite as the risky alternative
- 2026-11-15 s1: placed under independent-verifier (supports relation was really parent-child); statement now says what it adds: the check also gates what is learned; project content moved to consumption layer
- 2026-11-15 b3: refined with MPBench; statement unchanged; an ungated lesson write is the same failure as a poisoning attack
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts, also repeated-mistakes
- 2026-11-16 b11: hidden-outcome-labels-hurt-distillation attached (agent-skills study); statement unchanged
- 2026-11-16 b12: refined with Building effective agents; statement unchanged
- 2026-11-16 b13: output-vote-filter, revert-edit-on-suite-drop (techniques), model-tests-rarely-failing-and-correct (evidence-), guards-ablation-voting-backtracking and generated-tests-lift-debugging (evidence+) attached from UTGen/UTDebug; statement unchanged
- 2026-11-16 b13: child refine-to-green-overfits created (SWE-bench test-overfitting study); statement unchanged
- 2026-11-16 b13: self-refine-lowered-pass (evidence+) attached from ECLoop; statement unchanged
- 2026-11-16 b13: training-on-blind-rejects-collapsed (evidence-) attached; statement unchanged
- 2026-11-16 b14: refined with claudekit (counted line); statement unchanged
- 2026-11-16 b14: refined with the ExecCritic repo (counted line); statement unchanged
- 2026-11-16 b15: self-review-recovered-none (evidence+ and evidence-) attached from veriker admit-only-what-rederives; statement unchanged
- 2026-11-16 b16: verification-steps-track-success (evidence+) attached from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b25: running-own-tests-small-lift (evidence+) attached from SWT-Bench; statement unchanged
- 2026-11-16 b30: refined with the skills-in-the-wild benchmark (counted line; ExecCritic gloss shortened for room); unverified-refinement-needs-good-start (evidence+ and evidence-) attached; statement unchanged
- 2026-11-16 b30: refined with the self-evolving coding agents survey (counted line); statement unchanged
- 2026-11-16 b30: verifier-free-harness-edits-gained (evidence-) and harness-library-ablation (evidence+) attached from Harness^2; statement unchanged
- 2026-11-16 b31: refined with the Agentic Context Engine repo (counted line); statement unchanged
- 2026-11-16 b34: Implementations line from the Ramp background agent post (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the test impact analysis post (counted in the overflow); statement unchanged
- 2026-11-16 b34: Implementations line from the second copy of the test impact analysis post (counted in the overflow); statement unchanged
- 2026-11-16 f-b30: arxiv-org-abs-2607-10113 counted entry moved here from independent-verifier (verifier b30, log 3838); statement unchanged
- 2026-11-16 f-b30: claudekit and ExecCritic counted-entry glosses shortened for room (wording only); statement unchanged
- 2026-11-16 f-b30: harness-library-ablation detached (verifier b30, log 3911): both arms lack a verifier; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b49: Implementations line and six findings and techniques from Self-Debugging; statement unchanged
- 2026-11-16 b49: child debug-from-runtime-facts created from LDB; statement unchanged
- 2026-11-16 b50: refined with Meta's agentic program repair paper (counted line); test-feedback-after-edit-raised-repair attached; statement unchanged
- 2026-11-16 b51: impacted-test-feedback-cut-regressions (evidence+) and grepable-file-to-test-map (technique) attached from TDAD; statement unchanged
- 2026-11-16 b51: one-shot-self-skills-barely-beat-none (evidence+) attached from CoEvoSkills; statement unchanged
- 2026-11-16 b51: no-test-runs-barely-moved-resolve (evidence-) attached from To Run or Not to Run; statement unchanged
- 2026-11-16 b51: stronger-model-feedback-no-help (evidence+) attached from Fail-Fast, Restart-Smart; statement unchanged
- 2026-11-16 b52: child revise-self-tests-or-code created from TDD-Agent; statement unchanged
- 2026-11-16 b52: evidence attached from BOBA; statement unchanged
- 2026-11-16 b58: refined with the Claude Code best practices page; statement unchanged
- 2026-11-16 b58: refined with the subtask-level memory paper; statement unchanged
- 2026-11-16 b64: same-model-self-review-no-gain (evidence+) attached from Qiu and Gill's Adversarial Review paper; statement unchanged
- 2026-11-16 b66: refined with the LocAgent repo study; statement unchanged
- 2026-11-16 b66: refined with the LocAgent paper; statement unchanged
- 2026-11-16 b67: refined with the self-improving agents survey; statement unchanged
- 2026-11-17 f-b65: refined with the silent semantic failures preprint (verifier b65, missed item): resume with evidence, not a nudge; statement unchanged
- 2026-11-17 b71: refined with LangMem; statement unchanged
- 2026-11-17 b74: same-model-companion-no-effect and companions-hurt-loop-prone-task attached as evidence+ from the Cognitive Companion paper; statement unchanged
- 2026-11-17 b75: contrasts relation to unverified-trajectories-still-teach added (SERA); statement unchanged
- 2026-11-17 b79: refined with TestForge; test-agent-loop-beat-zero-shot (evidence+) attached; statement unchanged
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b95: scoped-regression-test-tool (technique) attached from the Issue-Test-Localizer repo study; statement unchanged
- 2026-11-17 b97: refined with the Memory Transfer Learning code repo; statement unchanged
- 2026-11-17 b98: refined with the Absolute Zero Reasoner repo study; executor-self-play-beat-curated-data and self-play-gain-grew-with-model-size attached; statement unchanged
- 2026-11-17 f-b95: user-reactions-as-labels made a child (verifier b95, log 14005); statement unchanged
- 2026-11-17 f-b96: verdict-free-refinement-missed-form-errors detached (verifier b96, log 14055): neither arm had an external verdict; statement unchanged
- 2026-11-17 f-b98: self-play-gain-grew-with-model-size detached (verifier b98, log 14196): every arm had the executor; statement unchanged
- 2026-11-17 f-b99: visible-fixes-mostly-after-pushback dropped (verifier b99, log 14418): sample selected by pushback; signed-off statement unchanged
- 2026-11-17 b108: Implementations line from the ProjectTest repo
- 2026-11-17 b111: refined with the AGENTS.md spec site study; statement unchanged
- 2026-11-17 f-m-b115: BMAD-METHOD loop guards (one change per round, revert on regression, round bound) recorded here after the m-b115 repair dropped them (verifier m-b115, log 16644); statement unchanged
- 2026-11-18 f-b139: compliant-runs-lost-more-without-tests (evidence+) attached, split from no-test-runs-barely-moved-resolve (verifier b139, log 19108); statement unchanged
- 2026-11-18 b159: Implementations line from the agents-never-forget repo study; statement unchanged
- 2026-11-18 b165: Implementations line from the Agent Workflow Memory repo study; statement unchanged
- 2026-11-18 c: debug-from-runtime-facts demoted to technique debug-from-runtime-facts, attached here ('give the model what the code actually did, such as variable values after each executed block' is a specific outside signal for the debug loop, a case of 'the outside check (tests, environment result) also picks what it learns from'; the parent's own relation calls runtime values 'the outside signal for debugging'.)
- 2026-11-18 c: user-reactions-as-labels demoted to technique user-reactions-as-labels, attached here ("Applied to an agent serving users: what a user does after a reply ... can be that outside signal" is a specific source of self-correction-needs-external-signal's "the outside check ... also picks what it learns from".)
- 2026-11-18 c: few-visible-examples-for-builders demoted to finding few-visible-examples-for-builders, attached here ('In one study (three runs per cell)... two visible example cases than none' is a measured result; it supports 'the outside check... also picks what it learns from. Without one it gets worse'.)
- 2026-11-26 p: owner accepted proposal self-correction-needs-external-signal@verification-walkthrough-2026-11-26; statement replaced
- 2026-11-26 verification closeout: display name changed to the reviewer-accepted name (review/verification-7-idea-rewordings-2026-11-26.md) after the owner's acceptance of its signed rewording was recorded and pulled (review/atlas-pulls/2026-11-26-7)
