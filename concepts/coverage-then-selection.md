---
name: More samples raise coverage; the gain ships only through selection
aliases: [coverage and selection, oracle pick versus deployable picker]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: match-compute-to-difficulty, type: overlaps, why: "shared: how extra inference compute pays; differs: that one picks the method per task, this one splits any sampling gain into coverage and selection"}
---
Extra samples raise coverage, the chance that some sample is right, but the result depends on a selector picking it without the hidden tests. Measure coverage and selection separately; an oracle pick overstates what ships.

## Implementations
- notes/items/arxiv-org-abs-2502-14382.md: S* treats generation (parallel samples plus debugging) and selection (execution-grounded pairwise picking) as separate stages, because few public tests cannot separate survivors
- notes/items/gh-swe-agent-swe-agent.md: the retry loop runs several attempts and has a model chooser pick one or a reviewer score them (unmeasured)
- notes/items/gh-gersteinlab-locagent.md: LocAgent runs two samples per task by default and merges their ranked locations by rank voting; the ensemble effect is not isolated
- notes/items/arxiv-org-abs-2604-03515.md: the taxonomy asks that single-attempt and multi-attempt scores be reported separately, since sampling can hide weak single attempts (unmeasured)
- sources/repos/OpenAutoCoder__Agentless.md: Agentless draws 40 SEARCH/REPLACE candidates per issue (4 location sets, 10 samples each, 1 greedy) and then selects among them with tests and a vote
- sources/repos/ScalingIntelligence__large_language_monkeys.md: every sample is stored with its own verifier flag, so coverage at any k is computed afterwards, apart from any selector (unmeasured in the repo)
- sources/repos/anthropics__claude-code-action.md: a review command fans out to specialist reviewers told to report only noteworthy feedback, then posts only what the orchestrator also deems noteworthy (unmeasured)
- sources/repos/gersteinlab__LocAgent.md: independent runs (default 2, temperature 1) are merged into one ranked list by majority vote or summed reciprocal rank; the merge's effect is not measured
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/README.md; benchmark sub-agents are same-model decomposition slots inside one task, never independent attempts with selection, so pass@1 claims hold (unmeasured)

## History
- 2026-11-16 b55: created from the S* paper note; no idea split a sampling gain into coverage and selection
- 2026-11-16 b60: refined with the SWE-agent repo study; statement unchanged
- 2026-11-16 b66: refined with the LocAgent repo study; statement unchanged
- 2026-11-17 b72: consensus-weighted-self-test-score (technique) attached from the code-model cascade paper; statement unchanged
- 2026-11-17 b74: codex-pass-at-100-far-above-pass-at-1, generated-test-agreement-raised-pass-at-1 and strong-model-tests-lift-weak-selection (evidence+) and dual-execution-agreement (technique) attached from CodeT; statement unchanged
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b81: refined with the Agent-as-a-Router paper; router-ood-gain-from-grader-cascade (evidence+) attached; statement unchanged
- 2026-11-17 f-b81: Agent-as-a-Router line removed (verifier b81, log 12307): router-ood-gain-from-grader-cascade already holds the same observation as evidence+; statement unchanged
- 2026-11-17 b100: refined with the Agentless repo study; statement unchanged
- 2026-11-17 b105: refined with the Large Language Monkeys repo study; statement unchanged
- 2026-11-17 b113: refined with the claude-code-action repository; statement unchanged
- 2026-11-17 b115: model-judged-majority-over-diffs (technique) attached from the Augment SWE-bench agent repo study; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the LocAgent repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
- 2026-11-18 b160: Implementations line from the trailofbits skills repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21319): sources/repos/trailofbits__skills.md line removed: rust-review is this repository's instance of find-all-then-filter-downstream, already cited from its AGENTS.md (log 21318); this idea is about samples and a selector, not review filtering; a second study of one repository is not a second source; statement unchanged
