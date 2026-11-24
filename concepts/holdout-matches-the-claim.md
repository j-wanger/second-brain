---
name: The held-out set is as general as the claim
aliases: [holdout by generality, no-holdout benchmark]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: freeze-memory-before-scoring, type: supports, why: "both keep what the agent was tuned on away from what it is scored on; this one sets how far away the scored set must be"}
---
Score an agent on held-out data as general as the claim made for it: unseen samples for one distribution, unseen tasks for a domain, unseen domains for a general claim. Without that, hardcoding the benchmark can score well.

## Implementations
- notes/items/arxiv-org-abs-2407-01502.md: AI Agents That Matter Table 1 matches in-distribution, out-of-distribution, held-out task and held-out domain sets to four levels of claim
- notes/items/arxiv-org-abs-2611-03219.md: a harness evolver picks the winner by pass rate on the same tasks it evolved on, with no held-out split, and reports 94-100% (the case to avoid)
- notes/items/gh-jennyzzt-dgm.md: the self-improvement diagnoser reads private test patches and results from the same task pools that score children, so selection partly fits the eval set (the case to avoid)
- notes/items/arxiv-org-abs-2610-21244.md, notes/items/gh-tianyucodings-jevharness.md: JevHarness selects and reports on the same 12 games (win rate 3/12 to 9/12 after 5 reflection rounds); its README admits this is not an unseen-game estimate (the case to avoid)
- notes/items/arxiv-org-abs-2611-02797.md: SelfImprove-Bench scores self-improving harnesses on a ladder: replay of earlier training tasks, unseen tasks at the same difficulty, harder ones, another game in the same capability group, or one from another group
- notes/items/arxiv-org-abs-2607-03523.md: report bug-finding or repair per bug source; a gain on planted mutants may not carry to real wrong outputs
- notes/items/gh-proteus-evolve-proteus.md: hidden scores still used for selection (the case to avoid)
- notes/items/gh-rohithreddybc-agentstats.md: each claim names its estimand
- +9 more like these: notes/items/gh-skillberry-ai-cap-evolve.md (fit rows lack holdout); notes/items/gh-cmpnd-ai-skilled-proposer.md; notes/items/arxiv-org-abs-2608-03392.md (family splits); notes/items/gh-google-research-harness2.md; notes/items/gh-stanford-iris-lab-meta-harness.md (avoid); notes/items/arxiv-org-abs-2607-09345.md (hold out whole units); notes/items/dev-to-ji-ai-claude-code-pretooluse-hook-80-of-91-secret-blocks-were-false-alarm.md (tuned on its scored set; avoid); notes/items/arxiv-org-abs-2504-16777.md (leaky pair split, inferred; avoid); notes/items/anthropic-com-engineering-writing-tools-for-agents.md (an agent rewriting its own tools from transcripts is checked on a held-out set, since the post warns it otherwise overfits (unmeasured))
- +2 more from lanes b39-b42 (listed without their own line): notes/items/arxiv-org-abs-2408-08435.md; notes/items/arxiv-org-abs-2509-14347.md
- notes/items/arxiv-org-abs-2306-09896.md: one test suite both feeds repair and judges correctness, with no held-out split (the case to avoid)
- notes/items/arxiv-org-abs-2610-14161.md: pair each pass metric with a second measure that hardcoding would collapse, such as output variety (the note's inference from one gamed session, unmeasured)
- notes/items/letta-com-blog-benchmarking-ai-agent-memory.md: a benchmark prompt carries rules tuned to one dataset, such as date arithmetic from file timestamps, so the comparison partly fits that benchmark (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2610-40758.md: judge a new rule or memory line on an unseen sibling case, not the case that triggered it; handling the trigger is only the practice pass rate (the note's proposal)
- notes/items/arxiv-org-abs-2310-02407.md: BugFarm's hardness is relative to the model it targets with and was measured on learned detectors, not test suites, so it supports no claim about test writers (the note's judgement)
- notes/items/arxiv-org-abs-2405-15842.md: gate settings tuned on a 30% validation split keep only Pareto points on cost against pass@1, which are reported on the 70% test split after checking the splits match within 5% greedy accuracy per model
- notes/items/arxiv-org-abs-2602-16763.md: the note infers a held-out split reused under repeated selection gets fitted by the search, so it should be replaced with newly made items after a fixed number of rounds; hiding it longer does not help (inferred, unmeasured)
- notes/items/arxiv-org-abs-2402-14992.md: do not choose audit or promotion items by discrimination measured on training runs; that fits the yardstick to past variants and breaks the audit split's independence (unmeasured)
- notes/items/gh-felipemaiapolo-tinybenchmarks.md: the gpirt blend weights are tuned on the same leaderboard population they are applied to, the overfitting a held-out audit split exists to catch (unmeasured)
- notes/items/arxiv-org-abs-2401-15788.md: a TF-IDF flaky classifier repeats each failure row by its frequency before a shuffled 10-fold split, so identical failures sit in train and test folds (the case to avoid; inflation inferred)
- notes/items/gh-winnin-farol.md: a merge-risk tool retuned its weights on the same commit histories it then reported AUC on, so its calibration is in-sample (the case to avoid)
- sources/repos/MrZoyo__deslop-GPT.md: field trials on real repositories stay out of skill tuning, and their reviewed patches are not golden solutions (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: a cross-vendor survival claim is made only for providers passed end-to-end with real credentials; shared fake-process coverage must not be reported as vendor coverage (unmeasured)
- sources/repos/eunomia-bpf__agentsight.md: the evaluation is a claim ledger marking each claim supported, partial or unsupported with its scope, plus a list of conclusions that may not be written, such as user speed-up without participants (unmeasured)
- bound: sources/repos/felipemaiapolo__tinyBenchmarks.md: each released anchor subset is the best of five random seeds chosen on the test set, so its reported error is selected on the data it reports (unmeasured)
- sources/repos/mehedisresearch__AGIT-Template.md: a benchmark for generating instruction files holds out whole repositories across splits and rewrites gold sections into generic intents, so repository specifics cannot be memorised (unmeasured)
- sources/repos/meridianlabs-ai__inspect_scout.md: judge prompts are iterated on a dev split of human-labelled cases and tested last on a held-out split, so the prompt is not fitted to its validation set (unmeasured)
- sources/repos/metauto-ai__HGM.md: the self-improvement diagnoser reads the hidden test patch and test results of the benchmark tasks the children are later scored on (the case to avoid; inherited from the DGM code)
- sources/repos/proteus-evolve__Proteus.md: hidden evaluator scores never enter the agent's prompts but still drive outer-loop accept and reject (the case to avoid)
- sources/repos/skillberry-ai__cap-evolve.md: docs/RESULTS.md reports 0.580 to 0.765 on 119 SWE-bench tasks with train equal to val and test, and itself marks the figures unconfirmed (the case to avoid)
- sources/repos/searchsim-org__knowledge-triage-skill.md: a shipped memory-type classifier is scored only by cross-validation on its own training set while the skill claims it ties typing to live conversations, and the skill was not tested on live sessions (the case to avoid, unmeasured)

## History
- 2026-11-16 b9: created from AI Agents That Matter; no idea set how far the test set must sit from what the agent was built on; benchmarks-without-holdout attached
- 2026-11-16 b10: in-domain-winner-loses-out-of-domain (evidence+) attached from BEIR; statement unchanged
- 2026-11-16 b12: flake-classifiers-overfit-project-vocabulary (evidence+) attached; statement unchanged
- 2026-11-16 b13: benchmark-signals-fail-on-real-outcomes (evidence+) attached; statement unchanged
- 2026-11-16 b18: refined with System1-Arena; statement unchanged
- 2026-11-16 b19: refined with SelfImprove-Bench; ladder findings and holdout-fixed-before-training attached; statement unchanged
- 2026-11-16 b20: refined with the continual harness-evolution paper; paraphrase-fixed-task-prompts (technique) attached; statement unchanged
- 2026-11-16 b20: shuffled-split-inflated-flake-prediction (evidence+) attached from the Chromium execution-failure flakiness paper; statement unchanged
- 2026-11-16 f-b19: fresh-tasks-versus-fixed-set (evidence+) dropped (verifier b19: a training-schedule result, mixed, not about the held-out set); statement unchanged
- 2026-11-16 b21: evolved-harness-named-benchmark-tasks (evidence+) attached from the AHE repo; statement unchanged
- 2026-11-16 b21: leakage-denylist-before-critic (technique) and unregularized-search-overfit-evolve-set (evidence+) attached from RRSI; statement unchanged
- 2026-11-16 b21: freeze-experiment-then-seal (technique) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b21: split-enforced-by-the-run-tool (technique) attached from Hermit; statement unchanged
- 2026-11-16 b21: refined with the DGM repo; statement unchanged
- 2026-11-16 b23: refined with Proteus; statement unchanged
- 2026-11-16 b23: refined with agentstats; statement unchanged
- 2026-11-16 b23: sealed-split-read-once (technique) attached from RSIHub; statement unchanged
- 2026-11-16 b23: refined with cap-evolve; the Proteus, agentstats and cap-evolve lines (all b23) folded into one counted line for room, content kept; statement unchanged
- 2026-11-16 b24: refined with JevHarness; statement unchanged
- 2026-11-16 b24: prompt-lift-shrank-on-unseen-bugs (evidence+) attached from hone; statement unchanged
- 2026-11-16 b26: refined with Anchored Self-Play; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 3 lines counted; the two JevHarness lines (paper and repo) merged into one
- 2026-11-16 b27: refined with skilled-proposer; statement unchanged
- 2026-11-16 b30: refined with the self-evolving coding agents survey (counted line); statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with the Harness2 repo (counted line); statement unchanged
- 2026-11-16 b32: refined with the Meta-Harness repo (counted line); regex-audit-for-task-names (technique) attached; statement unchanged
- 2026-11-16 b32: co-failure-predictor-leaky-split (evidence+) attached from Systemic Flakiness; statement unchanged
- 2026-11-16 b33: refined with the flaky-detection limits paper (counted line; two tail glosses shortened for room); flaky-detectors-fell-to-constant attached; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b35: refined with the PreToolUse secret-hook post (counted line); three glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b35: refined with Agent Memory, Revisited (counted line); borrowed-numbers-failed-recheck (evidence+) attached; SelfImprove-Bench gloss shortened for room, content kept; statement unchanged
- 2026-11-16 f-b32: refined with Systemic Flakiness (counted line, the case to avoid), replacing the dropped finding co-failure-predictor-leaky-split (verifier b32, log 4298: the leak's effect is inferred, not measured); statement unchanged; SelfImprove-Bench, 2611-03219 and DGM lines reworded shorter for room, content kept
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b41: refined with ADAS; statement unchanged
- 2026-11-16 b41: refined with the silent CI failures study (counted line); statement unchanged
- 2026-11-16 b40: time-ordered-splits (technique) attached from Google's speculative testing paper; statement unchanged
- 2026-11-16 f-b35: 2607-03523 counted entry restored to its full line (verifiers b35 log 4719 and m-b35 log 5382: the shortened gloss dropped the planted-mutants-versus-real-wrong-outputs claim); Agent Memory, Revisited counted entry removed (verifier b35 log 4721: already stored as borrowed-numbers-failed-recheck); statement unchanged
- 2026-11-16 f-b35: Proteus and agentstats counted entries written out as full lines with their glosses unchanged, so the counted line sits past the first 8 and the restored 2607-03523 line fits the cap without shortening any gloss; count +10 to +8; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 2 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b49: Implementations line from Anthropic's writing-tools post; statement unchanged
- 2026-11-16 b49: Implementations line from Is Self-Repair a Silver Bullet; statement unchanged
- 2026-11-16 b51: fitted-audit-rules-matched-all (evidence+) attached from Building to the Test; statement unchanged
- 2026-11-16 b52: refined with Gungnir; exact-match-acceptance-hardcoded attached; statement unchanged
- 2026-11-16 f-b49: 2306-09896 line moved to refine-to-green-overfits (verifier b49, log 7312); statement unchanged
- 2026-11-16 b61: refined with Letta's LoCoMo post; statement unchanged
- 2026-11-17 b69: refined with BugFarm; statement unchanged
- 2026-11-17 b72: refined with the code-model cascade paper; statement unchanged
- 2026-11-17 b76: refined with the benchmark saturation study; statement unchanged
- 2026-11-17 b78: refined with tinyBenchmarks; statement unchanged
- 2026-11-17 b80: refined with the tinyBenchmarks repo; statement unchanged
- 2026-11-17 b82: refined with the flaky failure classifier evaluation; statement unchanged
- 2026-11-17 b85: refined with farol; statement unchanged
- 2026-11-17 b95: train-reward-up-heldout-collapsed (evidence+) attached from the Reef repo study; statement unchanged
- 2026-11-17 b99: refined with the deslop repo study; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator persistent-host research; statement unchanged
- 2026-11-17 b124: refined with the AgentSight repo study; statement unchanged
- 2026-11-17 b127: eval-server-sole-scoring-path (technique) attached from the GEPA repo study; statement unchanged
- 2026-11-17 f-b125: tinyBenchmarks bound added (verifier b125, log 17389): released subsets selected as best of five seeds on the test set; statement unchanged
- 2026-11-18 b140: Implementations line from the instruction-file study's replication repo
- 2026-11-18 b140: Implementations line from the Inspect Scout repo study; statement unchanged
- 2026-11-18 b140: Implementations line from the Huxley-Godel Machine repo study; statement unchanged
- 2026-11-18 b141: synthetic-tasks-train-only (technique) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 b147: leak-check-on-harness-changes attached from the OpenQodex repo study; statement unchanged
- 2026-11-18 b150: refined with the Proteus repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the cap-evolve repo study; statement unchanged
- 2026-11-18 f-b154: Implementations line from the knowledge-triage skill repo study, replacing the dropped finding memory-type-classifier-cv-on-own-data (verifier b154, log 20542); statement unchanged
- 2026-11-18 b160: Implementations line from the narc repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21354): sources/repos/tranhuuhuy297__narc.md line removed: the 100.0%-on-1419-cases result set against real-history error is a measured result, now the finding author-corpus-perfect-real-history-not (evidence+); statement unchanged
- 2026-11-18 f-fix-b163: author-corpus-perfect-real-history-not dropped and weakening-checker-third-worth-a-look attached as evidence+ in its place (verifier fix-b163, log 21959): one narc result is stored once; statement unchanged
- 2026-11-18 c: fit-on-training-items-only demoted to technique fit-on-training-items-only, attached here ("Fit them on training items only" because "a fit on all items leaks the test outcomes" is a way to keep the held-out set actually held out, as holdout-matches-the-claim requires ("score ... on held-out data").)
- 2026-11-23 b177: retriever-gain-on-dev-flat-on-heldout (evidence+) attached from Agent Retrieval Bench; statement unchanged
