---
name: A public benchmark's score can reflect memorised answers
aliases: [pretraining contamination, benchmark contamination]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "pretraining-familiarity-need-not-help", type: "contrasts", why: "shared: what the model saw in pretraining; differs: here memorised answers to fixed public test items can inflate a score, there one two-organization comparison found no significant advantage from likely codebase familiarity, not proof of equivalence or absence"}
  - {to: "freeze-memory-before-scoring", type: "overlaps", why: "shared: test answers reaching the model can inflate the score or give unintended assistance, though exposure alone is not proven impact; differs: here through training data, there through learned memory or context helpers"}
---
A public benchmark's score can reflect answers the model memorised in training rather than skill. Public availability and training dates are clues, not proof; probe where useful, and keep possible exposure, observed use and demonstrated impact apart.

## Implementations
- notes/items/arxiv-org-abs-2508-00408.md: on ULT's decontaminated, high-complexity functions, models scored Pass@1 12.69% against 57.74% on TestEval, but complexity and decontamination changed together, so contamination's share is not separated (confounded)
- notes/items/gh-facebookresearch-swe-sweep.md: bugs from public history guarded only by a prompt rule and deleting .git, with no recall detection; hidden tests and gold fixes ship in the public task folders (unmeasured; the case to avoid)
- notes/items/latent-space-reading-end-swe-bench-verified.md: the benchmark's maintainers stopped reporting its score once probing found memorised answers, and recommend a successor with less detected contamination, for relative comparison, not proof of none (unmeasured)
- notes/items/gh-commit-0-commit0.md: rebuilding famous libraries from their own tests risks memorization, and the paper's 10-gram overlap check is weak (the note's judgment, unmeasured)
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench keeps mining fresh tasks and marks a model's result on tasks created before its release date as possibly contaminated (unmeasured)
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench reuses SWE-bench issues, most of which predate model training cutoffs (unmeasured)
- notes/items/gh-evalplus-evalplus.md: HumanEval+ and MBPP+ are widely published, so contamination is likely for current models (inferred, unmeasured)
- notes/items/gh-stryker-mutator-stryker-js.md: models have read public mutation-operator tables, so tests can be tuned to the known operators; plant bugs outside them rather than score on a public tool's mutants (inferred)
- +13 more like these: notes/items/arxiv-org-abs-2506-12286.md; notes/items/gh-multi-swe-bench-multi-swe-bench.md; notes/items/arxiv-org-abs-2401-04621.md; notes/items/gh-focus-trap-focus-trap.md; notes/items/arxiv-org-abs-2601-06789.md; notes/items/gh-livecodebench-livecodebench.md; notes/items/arxiv-org-abs-2508-00408.md; sources/repos/hyang0129__onlycodes.md; sources/repos/mozilla__bugbug.md; sources/repos/logic-star-ai__swt-bench.md; sources/repos/thunlp__DebugBench.md
- notes/items/arxiv-org-abs-2506-12286.md: The SWE-Bench Illusion compares probe success on SWE-bench Verified with newer issues and outside repos; the authors infer recall from the gaps and cannot separate it from learned common patterns
- notes/items/gh-multi-swe-bench-multi-swe-bench.md: Multi-SWE-bench's PRs, issues and test patches are public since April 2025, so the note infers newer models have seen them and prefers freshly planted bugs (unmeasured)
- notes/items/arxiv-org-abs-2401-04621.md: DebugBench avoids older, likely memorized debugging sets by planting bugs in post-July-2022 LeetCode solutions (unmeasured)
- notes/items/gh-focus-trap-focus-trap.md: a widely used library chosen as an evaluation module may be known from training data, a risk for a track whose agents must never see the code (inferred)
- notes/items/arxiv-org-abs-2601-06789.md: an experience corpus mined from public fixes of repositories over 100 stars, with no stated exclusion or time cutoff, may hold the benchmark's own fixes, so part of the memory gain could be leakage (inferred, not shown)
- notes/items/gh-focus-trap-focus-trap.md: a widely used library chosen as an evaluation module may be known from training data, a risk for an evaluation whose agents must not have seen the code (inferred)
- notes/items/gh-livecodebench-livecodebench.md: date filtering is post-hoc and statistical and shows nothing about a single run, so per-run isolation evidence stays the proof and dates a second, cheap signal (unmeasured)
- notes/items/arxiv-org-abs-2508-00408.md: ULT drops a function only when its name appears in a test or assert anywhere in the corpus; a name match misses renamed or paraphrased tests, so it is no proof of absence (unmeasured)
- notes/items/gh-livecodebench-livecodebench.md: date filtering is post-hoc and statistical and shows nothing about a single run, so dates are a second, cheap signal (unmeasured)
- sources/repos/hyang0129__onlycodes.md: task inputs are generated per instance from a hash of its id instead of committed files, so a memorised published answer cannot be reused (unmeasured)
- sources/repos/mozilla__bugbug.md: the build-repair eval skips examples whose fix landed before the latest training cutoff among the models used (unmeasured)
- sources/repos/logic-star-ai__swt-bench.md: a seeded subset balanced before and after a training cutoff (default 2023-04-30) compares scores across it (unmeasured)
- sources/repos/thunlp__DebugBench.md: repo README: all instances were released after June 2022, to postdate older training data (unmeasured)

## History
- 2026-11-16 f-b9: created from the SWE-bench Verified retirement writeup (verifier b9: the b9 resolver's store_gap said no idea covered pretraining contamination, so the outcome is new); models-reproduce-gold-patches (evidence+) and contamination-auditor-agent (technique) moved here from freeze-memory-before-scoring; post-cutoff-and-leak-filter (technique) also attached
- 2026-11-16 b14: refined with Commit0; statement unchanged
- 2026-11-16 b16: refined with SWE-rebench; statement unchanged
- 2026-11-16 b16: encrypt-shared-traces (technique) attached from the Holistic Agent Leaderboard; statement unchanged
- 2026-11-16 b18: mutate-task-parameters (technique) attached from HANDBOOK.md; statement unchanged
- 2026-11-16 b18: recall-leak-survives-prompt (evidence+) attached from Shortcutting the Fix; statement unchanged
- 2026-11-16 b18: leak-inflation-model-specific (evidence+) attached from SWE-Bench Pro Verified; statement unchanged
- 2026-11-16 b18: private-or-post-cutoff-tasks (technique) attached from Harness or Model?; statement unchanged
- 2026-11-16 f-b18: leak-inflation-model-specific detached (verifier b18: sandbox answer leaks, not memorised answers); statement unchanged
- 2026-11-16 b20: Sources line on models-reproduce-gold-patches from Epoch AI's SWE-bench Verified review; statement unchanged
- 2026-11-16 b21: refined with SWE-sweep; statement unchanged
- 2026-11-16 b25: refined with SWT-Bench; statement unchanged
- 2026-11-16 b27: refined with EvalPlus; statement unchanged
- 2026-11-16 b28: refined with StrykerJS; statement unchanged
- 2026-11-16 b67: refined with The SWE-Bench Illusion; statement unchanged
- 2026-11-17 b68: refined with Multi-SWE-bench; statement unchanged
- 2026-11-16 b70: refined with DebugBench; statement unchanged
- 2026-11-17 b70: refined with focus-trap; statement unchanged
- 2026-11-17 b72: refined with MemGovern; statement unchanged
- 2026-11-17 f-b70: focus-trap line put in general words (verifier b70, log 10870); statement unchanged
- 2026-11-17 b77: refined with LiveCodeBench; dated-items-cumulative-releases (technique) and post-cutoff-scores-dropped (evidence+) attached; statement unchanged
- 2026-11-17 b79: refined with the ULT benchmark paper; decontaminated-complex-functions-scored-far-lower (evidence+) and paired-leaked-control-split (technique) attached; statement unchanged
- 2026-11-17 f-b77: verifier b77 (log 11865): LiveCodeBench line no longer calls run isolation the proof, since isolation cannot show training exposure; statement unchanged
- 2026-11-17 f-b79: decontaminated-complex-functions-scored-far-lower detached and recorded as a confounded Implementations line (verifier b79, log 12106); statement unchanged
- 2026-11-17 b95: thirteen-gram-contamination-screen (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b125: refined with the SWE-sweep repo study; statement unchanged
- 2026-11-17 f-b125: verifier b125 (log 17341): SWE-sweep repo line removed; the b21 SWE-sweep line already records the prompt rule with no recall detection as the case to avoid; statement unchanged
- 2026-11-17 b131: Implementations line from the onlycodes repo study
- 2026-11-18 b143: refined with the bugbug repo study; statement unchanged
- 2026-11-18 f-b139: verifier b139 (log 19064): Implementations line from the SWT-Bench repo study, moved from dated-items-cumulative-releases; statement unchanged
- 2026-11-18 b152: reject-training-cases-near-sealed (technique) attached from the Governance-Agents repo study; statement unchanged
- 2026-11-18 b159: Implementations line from the DebugBench repo study; statement unchanged
- 2026-11-18 f-assess: contrasts relation to pretraining-familiarity-need-not-help added (assessment item 6); its RevMate finding is not counter-evidence, since live new patches have no memorisable answers; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 evaluation closeout: relation why (to freeze-memory-before-scoring) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); relation why (to pretraining-familiarity-need-not-help) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal benchmark-contamination@evaluation-walkthrough-2026-11-27; statement replaced
