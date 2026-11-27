---
name: "Validate reference labels against task evidence"
aliases: [pooling bias, judgment holes, Hole@k]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: ground-truth-unknown, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: planted-ground-truth, type: supports, why: "planted items are one way to fix labels before any system runs"}
  - {to: "check-the-scoring-instrument", type: "supports", why: "a label set validated only by one system's output is an instrument that can favour it"}
  - {to: "check-the-scoring-instrument", type: "overlaps", why: "shared: a measurement can favour what built or validated it; differs: this idea is labels validated by one system, that one grading, logging and cost code"}
---
Labels drawn from one compared system's output can favour it: what only the others find scores as wrong. Compared systems may suggest candidates, but check labels against task evidence and credit valid answers the reference lacks.

## Implementations
- notes/items/arxiv-org-abs-2104-08663.md: BEIR measures the unlabelled share of each retriever's top 10 (Hole@10) and relabels one dataset to show the bias
- notes/items/doi-org-10-1145-2950290-2950361.md: a selector scored against another selector measures disagreement, not misses; use the tests that failed in a full run (the case to avoid)
- notes/items/arxiv-org-abs-2307-00714.md: SecretBench mined its candidates with two compared tools' regexes, which the authors admit favours those tools' recall (the case to avoid)
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB keeps only tests one fixer agent can pass, then scores review tools with that same fixer, biasing the set toward what it can fix (the case to avoid)
- notes/items/aclanthology-org-2026-findings-acl-1976.md: a difficulty filter keeping bugs that evade one model's suites tunes difficulty to that model (unmeasured)
- notes/items/arxiv-org-abs-2504-21798.md, notes/items/gh-swe-bench-swe-smith.md: bugs kept only when the existing suite catches them are bugs that suite finds, so they say nothing of hardness for another tester (the note's reading, unmeasured)
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench labels each system's unmatched findings afterwards, so augmented recall's denominator depends on the system: a diagnostic, not a ranking (unmeasured)
- +4 more like these: notes/items/arxiv-org-abs-2609-35841.md (planter from the tester's lineage, unmeasured); notes/items/gh-scaleapi-swe-bench-pro-os.md (hard subset from model failures; avoid, unmeasured); notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md (replay label from baseline reads; avoid); notes/items/gh-alibaba-aacr-bench.md (labels mostly from scored models; avoid)
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: each vendor wins its own reviewer benchmark on the same 50 PRs, so neither ranking should choose a reviewer
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: precision counts every unmatched comment against the reviewer, even one flagging a real bug the ground truth lacks
- notes/items/arxiv-org-abs-2602-08146.md: mutants written by the tester's own model family may teach it that model's habits rather than real faults, so model-written mutants stay out of the scoring set (inferred, unmeasured)
- notes/items/arxiv-org-abs-2603-25226.md: a web-testing benchmark scores agent checklists against a gold checklist, so valid tests outside the gold list cannot be scored, as the authors admit (unmeasured)
- notes/items/arxiv-org-abs-2310-02407.md: BugFarm confirms a planted bug only if an existing test kills it, which biases the bug set toward bugs existing tests already reach (the note's judgement)
- notes/items/gh-withmartian-code-review-benchmark.md: any fixed gold set is incomplete, so a real bug the annotators missed scores as a false positive; sample unmatched findings first and investigate when several strong tools agree against the gold set (unmeasured)
- notes/items/arxiv-org-abs-2604-13759.md: Cognitive Companion trains its hidden-state probe on labels from the model companion it is compared with, scoring AUROC 0.840 on 35 examples (the case to avoid)
- notes/items/arxiv-org-abs-2601-10343.md: checklists generated from a reference agent's trajectories risk turning what that agent happened to do into required rules (inferred)
- notes/items/arxiv-org-abs-2609-00081.md: CAT grows its ground truth by pooling the confirmed reports of several strong models, systems of the kind the benchmark then ranks, until no new bug appears (the case to avoid)
- sources/repos/DeusData__codebase-memory-mcp.md: an eval plan authors two question sets grep-first (never via the graph tool under test), two graph-first, and labels one set openly as graph-favouring (unmeasured)
- sources/repos/anthropics__skills.md: eval-audit.md: gold taken from one model's outputs rewards imitating that model, worst in a migration, where it makes the incumbent look best by construction (unmeasured)
- sources/repos/withmartian__code-review-benchmark.md: the methodology proposes over-generating candidate bugs with models and filtering them with humans or calibrated judges, since a human-written gold set caps recall at human performance; recognition is easier than generation (unmeasured)
- sources/runs/run-planted-batch-b51.md: second-brain's planted test had a model outside the pipeline write its 21 expected outcomes before the round (unmeasured: nothing was compared)

## History
- 2026-11-16 b10: created from BEIR; no idea covered labels pooled from a compared system
- 2026-11-16 b11: refined with the static test selection study; statement unchanged
- 2026-11-16 b12: refined with the secret-detection tools study; statement unchanged
- 2026-11-16 b17: refined with c-CRAB; statement unchanged
- 2026-11-16 b23: refined with SWE-bench Pro; statement unchanged
- 2026-11-16 b25: refined with SWE-Mutation (filter tuned to one model); mutant-generator-swap-barely-moved (evidence-) attached, so "favour" became "can favour"
- 2026-11-16 b25: refined with SWE-smith; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 0 lines counted; one gloss shortened, content kept
- 2026-11-16 b27: refined with the test-aware mutant generation paper; two earlier glosses shortened for room; statement unchanged
- 2026-11-16 b28: refined with the SWE-smith repo (added to the SWE-smith paper line, same reading); statement unchanged
- 2026-11-16 b29: refined with ReviewBench; two glosses shortened for room; statement unchanged; gold-set-mostly-from-two-producers and leave-producer-out-scoring attached
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with Entire's agentic-search post (counted line); statement unchanged
- 2026-11-16 b32: run-all-on-a-sample-of-changes (technique) attached from Predictive Test Selection; statement unchanged
- 2026-11-16 b36: refined with AACR-Bench (counted line); one older gloss shortened for room, wording only; statement unchanged
- 2026-11-16 s3: restored the signed-off text; the b25 rewording (made by a lane that did not know of the sign-off) is filed as proposal label-independent-of-compared-systems@b25 for the owner
- 2026-11-16 p: owner accepted proposal label-independent-of-compared-systems@b25; statement replaced
- 2026-11-16 b48: refined with Tenki's per-bug reviewer benchmark; statement unchanged
- 2026-11-16 b48: refined with Tenki's per-bug reviewer benchmark (unlabelled true finds); statement unchanged
- 2026-11-16 b55: refined, Implementations line from AdverTest
- 2026-11-16 f-b55: refined with the web-testing benchmark's gold-checklist gap (verifier b55, missed item at log 8487); statement unchanged
- 2026-11-17 b69: refined with BugFarm; statement unchanged
- 2026-11-17 b72: refined with Martian's Code Review Bench; statement unchanged
- 2026-11-17 b74: hidden-state-probe-proxy-labels attached as evidence+ from the Cognitive Companion paper; statement unchanged
- 2026-11-17 f-b74: verifier b74 (log 11431): Cognitive Companion probe recorded as a case-to-avoid line instead of an evidence+ finding; statement unchanged
- 2026-11-17 b79: pool-reports-until-no-new-bug (technique) attached from the CAT web-app testing benchmark; statement unchanged
- 2026-11-17 b80: refined with OctoBench; statement unchanged
- 2026-11-17 f-b79: CAT pooling recorded as the case to avoid (verifier b79, log 12183); pool-reports-until-no-new-bug dropped as a technique; statement unchanged
- 2026-11-17 b91: Implementations line from codebase-memory-mcp
- 2026-11-17 f-b91: codebase-memory-mcp line corrected (verifier b91, log 13569): only two sets are grep-first, two are graph-first and unlabelled, and one is labelled graph-favouring
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 f-b116: hole-at-k-unjudged-share (technique) attached (verifier b116); statement unchanged
- 2026-11-17 f-b117: fixer-pass-filter-cut-review-benchmark moved to check-the-scoring-instrument (verifier b117); statement unchanged
- 2026-11-18 b152: overlaps relation from own-benchmark-errors-flatter (created from the Reticle repo study); statement unchanged
- 2026-11-18 b152: refined with the ReviewBench repo study; statement unchanged
- 2026-11-18 f-b152: verifier b152 (log 20324): the same repository's same claim is already cited on this item: the ReviewBench post note already records the agent-dependent augmented-recall denominator; review-bench__ReviewBench line removed; statement unchanged
- 2026-11-18 b163: refined with a second code-review-benchmark (withmartian) repo study; statement unchanged
- 2026-11-18 f-b166b: owner ruling on verifier b166 (log 22226): planted-test labelling added as an unmeasured Implementations line, not evidence; statement unchanged
- 2026-11-27 evaluation closeout: relation why (to check-the-scoring-instrument, type supports) revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-metadata-2026-11-27.json); relation why (to check-the-scoring-instrument, type overlaps) revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal label-independent-of-compared-systems@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
