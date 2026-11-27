---
name: "Read failures before turning them into rules"
aliases: [error analysis, failure taxonomy, open coding of traces]
kind: process
parent: null
theme: evaluation
io: {input: "real traces, failure reports and the requirements they bear on", operation: "read each record for what went wrong, what was expected and what is uncertain; keep planted, synthetic and unconfirmed reports apart from real incidents; group recurring patterns where useful, weighing severity and exposure; fix clear bugs when authorized and keep a regression check", output: "read failures, any grouped patterns with priorities, and candidate checks"}
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: unattributed-results, role: also}
relations:
  - {to: "separate-retrieval-from-use", type: "supports", why: "finding, receiving, using and benefiting are one split that reading failures can turn up"}
  - {to: "deterministic-baseline-first", type: "supports", why: "where a read failure becomes a check, use code where it meets the requirements and model judgment where needed"}
---
Before turning failures into rules or checks, read enough of each record to establish what went wrong, what was expected and what remains uncertain. Group recurring patterns where that helps prioritize, weighing severity and exposure; fix clear bugs when authorized.

## Implementations
- notes/items/gh-hamelsmu-evals-skills.md: evals-skills error-analysis skill: random sample of about 100 full traces, observations not explanations, model grouping only after a human has read 30-50, stop when the last 20 traces add no category; one binary judge per remaining failure mode
- notes/items/jxnl-co-writing-2025-09-11-why-grep-beat-embeddings-in-our-swe-bench-agent-lesso.md: look at 5-10 examples end to end before any metric; a component metric (embedding quality) need not move the end score
- notes/items/andymadge-com-2026-03-10-git-hooks-comparison.md: block the hook's bypass flag only after a real bypass, not in advance (unmeasured)
- notes/items/docs-github-com-en-code-security-how-tos-secure-your-secrets-prevent-future-leak.md: add a local pattern for uncovered key types only if a real leak of that kind happens, not for imagined problems (unmeasured)
- notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md: skill authoring starts from evaluation of where agents fail and watches real traces for unexpected paths (unmeasured)
- notes/items/arize-com-resources-agent-evals-from-traces.md: a vendor tutorial: read traces end to end, open-code defects, group them by axial coding, rank categories by frequency and severity, one evaluator each (unmeasured)
- notes/items/arxiv-org-abs-2510-11977.md: model rubric analysis of transcripts, spot-checked by hand, only proposes failure classes; deterministic checks then grade them (the note's recommendation, unmeasured)
- notes/items/arxiv-org-abs-2604-11641.md: CodeTraceBench labels each failed run by tracing back from the failing test to the first wrong decision, typed from a fixed list; 15% double-labelled
- +3 more like these: notes/items/arxiv-org-abs-2603-27745.md (unmeasured); notes/items/evilmartians-com-chronicles-stop-writing-rules-in-agents-md-use-agent-hooks-and-.md; notes/items/arxiv-org-abs-2503-13657.md (MAST: grounded-theory coding of 150+ multi-agent traces into 14 failure modes so an intervention shows which failures it removed)
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: the note proposes grouping a flake report by a normalised first error line, paths and digits stripped, so one cause across files is one class (inferred, unmeasured)
- notes/items/ghuntley-com-ralph.md: the Ralph operator watches the agent's stream and fixes bad behaviour by tuning the prompt, not by adding machinery (unmeasured)
- notes/items/arxiv-org-abs-2601-19287.md: tag each review finding with one of about eight fixed themes, by hand or rule rather than a model at a scale of tens, to see which kinds of finding tests miss (the note's plan)
- notes/items/gh-nodejs-node-pull-63361.md: the note declines a sweep or lint over 13 fixed sleeps in live tests, ruling on one only after a real-run failure (unmeasured)
- notes/items/arxiv-org-abs-2606-19380.md: ClayBuddy sorts each coding-agent safety failure into underspecification, capability or harness, and gives each stage a matching fix (unmeasured)
- notes/items/arxiv-org-abs-2511-00197.md: the study reads logged trajectories, segmented into diagnosis, reproduction, hypothesis, implementation and verification phases, to show signal beyond pass or fail (nine runs hand-read)
- notes/items/gh-gmatht-pi-deadloop.md: log loop counters (repeated identical calls, repeated reads) per run to learn whether agents actually loop before building an intervention (unmeasured)
- notes/items/arxiv-org-abs-2505-08638.md: TRAIL gives about 20 leaf error categories in three branches (reasoning, system execution, planning and coordination) as a ready label set, but its labels drift even in its own ground truth
- notes/items/arxiv-org-abs-2609-00081.md: CAT names three testing-agent failure patterns from traces: mirage reasoning (explaining away visible evidence), insufficient interaction coverage, and spec hallucination (own priors treated as requirements); no shares given
- sources/repos/Arize-ai__phoenix.md: Phoenix's error-analysis skill open-codes sampled traces, then axial-codes the notes into narrow one-dimension labels with counts; its anti-patterns list says let observed failures drive evaluators (unmeasured)

- sources/repos/IcyFeather233__Awesome-LLM-Agent-Trajectory-Analysis.md: a survey frames agent failures as embedded in long, language-heavy trajectories rather than deterministic code bugs, so reading trajectories is the route to diagnosis and fixes (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's eval loop reads transcripts, not just grades: several approaches tried means a vague instruction, one misapplied too broad, stalling no default, a helper rewritten each run a script to bundle (unmeasured)
- sources/repos/hamelsmu__evals-skills.md: the error-analysis skill reviews about 100 traces, lets categories emerge rather than predefining them, stops when the last 20 show no new failure type, and notes only the first thing that went wrong per trace
- sources/repos/hamelsmu__evals-skills.md: the review-interface skill shows the full trace with intermediate steps collapsed, binary Pass/Fail as the main action and free-text notes, no predefined tags in the first build (unmeasured)
- sources/repos/hyang0129__onlycodes.md: model log reviewers label trajectories from a fixed vocabulary of pathologies, such as amnesiac retry and verification theater, and a synthesizer reuses existing pattern ids before coining new ones (unmeasured)
- bound: sources/repos/langfuse__langfuse.md: an issues judge reports one problem per trace, the one with the biggest effect on the result by a fixed priority order, not the first thing that went wrong (unmeasured)

## History
- 2026-11-16 b4: created from evals-skills; no idea in the store covers choosing what to measure
- 2026-11-16 b5: refined with the grep-vs-embeddings post; statement unchanged
- 2026-11-16 b7: refined with the Git hook frameworks comparison; statement unchanged; add a check only for an observed failure
- 2026-11-16 b7: refined with GitHub push protection docs; statement unchanged
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 b13: tag-misses-by-construct (technique) attached; statement unchanged
- 2026-11-16 b15: refined with Arize's agent-evals tutorial; regression-set-by-confirmation (technique) attached; statement unchanged
- 2026-11-16 b16: refined with the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 f-b15: the two-reviewers code-versus-judge rule removed from the Arize line and moved to deterministic-baseline-first (verifier b15: that idea is its home); statement unchanged
- 2026-11-16 b17: refined with CodeTracer; statement unchanged
- 2026-11-16 b22: group-failures-by-first-line (technique) attached from Node.js reliability reports; statement unchanged
- 2026-11-16 b24: ask-judge-for-borderline-cases and model-clustering-rounds (techniques) attached from Docent; statement unchanged
- 2026-11-16 b26: refined with NITR; statement unchanged
- 2026-11-16 b29: child label-first-unrecoverable-step created from AgentRx; statement unchanged
- 2026-11-16 b32: flaky-tests-fail-in-groups (evidence+) and group-tests-by-failing-run-set (technique) attached from Systemic Flakiness; statement unchanged
- 2026-11-16 b32: flaky-build-categories (evidence+) attached from Flaky Builds in GitHub Actions; statement unchanged
- 2026-11-16 b35: refined with the Evil Martians agent-hooks post (counted line); statement unchanged
- 2026-11-16 b39: infrastructure-top-cause-of-red-main (evidence+) and rotating-owner-tags-red-cause (technique) attached from the flaky-test cost case study; statement unchanged
- 2026-11-16 b43: evidence attached from the Claude Code hooks reference; statement unchanged
- 2026-11-16 b45: Implementations line from dotnet Build Analysis Known Issues; statement unchanged
- 2026-11-16 b50: refined with MAST (counted line); statement unchanged; mast-failure-mode-shares and annotator agreement attached
- 2026-11-16 b51: environment-faults-led-first-try-failures (evidence+) attached from the reasoning-effort study; statement unchanged
- 2026-11-16 b52: evidence attached from the cost-inefficient behaviours paper; statement unchanged
- 2026-11-16 b66: refined with the MSR review-themes study; statement unchanged
- 2026-11-17 b68: refined with Node PR 63361; statement unchanged
- 2026-11-17 b73: refined with ClayBuddy; statement unchanged
- 2026-11-17 b74: refined with the trajectory study (2511.00197); thought-action-result-steps attached; statement unchanged
- 2026-11-17 b75: refined with pi-deadloop; statement unchanged
- 2026-11-17 b76: refined with TRAIL; statement unchanged
- 2026-11-17 b78: failed-ci-logs-showed-no-cleanup-errors (evidence+) attached from the Node fs.rm docs study; statement unchanged
- 2026-11-17 b79: refined with the CAT web-app testing benchmark; statement unchanged
- 2026-11-17 f-b76: trace-errors-mostly-format detached and dropped (verifier b76, log 11685); statement unchanged
- 2026-11-17 b88: refined with the Phoenix repo; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the trajectory-analysis survey repo
- 2026-11-17 b115: distill-then-analyze-own-transcripts (technique) and transcript-distiller-30x-compression (evidence+) attached from the agent-deck repo study; statement unchanged
- 2026-11-17 b115: refined with the uv repo study; statement unchanged
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; signed-off statement unchanged
- 2026-11-17 f-b115: uv transcript-retention line removed (verifier b115: keeping transcripts is a precondition for error analysis, not an instance of it); statement unchanged
- 2026-11-17 b130: refined with the evals-skills repo study; two-step-synthetic-inputs (technique) attached; statement unchanged
- 2026-11-17 b130: refined with the evals-skills review-interface skill; statement unchanged
- 2026-11-17 b131: Implementations line from the onlycodes repo study
- 2026-11-18 b148: Implementations line from the TRAIL repo study; statement unchanged
- 2026-11-18 f-b148: verifier b148 (log 19850): the idea already cites the TRAIL paper's taxonomy as a ready label set; naming two of its categories adds a nuance, not an instance; patronus-ai__trail-benchmark line removed; statement unchanged
- 2026-11-18 b155: commit-anchored-session-timeline and turns-split-at-real-prompts (technique) attached from the claude-code-transcripts repo study; statement unchanged
- 2026-11-18 f-b138: bound line from the langfuse repo study (verifier b138, log 18848), in place of the dropped technique judge-reports-most-damaging-cause
- 2026-11-27 evaluation closeout: io.input revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); io.operation revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); io.output revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); relation why (to deterministic-baseline-first) revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); relation why (to separate-retrieval-from-use) revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-metadata-2026-11-26.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal error-analysis-before-evaluators@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/1 (sources/owner/2026-11-26-walkthrough-evaluation-1-cases-and-checks.md; review/evaluation-1-idea-rewordings-2026-11-26.md) after the accepted rewording was pulled.
