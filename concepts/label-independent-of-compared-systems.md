---
name: Draw ground-truth labels independent of the systems compared
aliases: [pooling bias, judgment holes, Hole@k]
kind: principle
parent: null
hubs:
  - {hub: ground-truth-unknown, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: planted-ground-truth, type: supports, why: "planted items are one way to fix labels before any system runs"}
  - {to: check-the-scoring-instrument, type: supports, why: "a label set built from one system is an instrument that favours it"}
---
Labels drawn from one compared system's output can favour that system: what only the others find goes unlabelled and scores as wrong. Label the items a task actually needed, independent of any system being compared.

## Implementations
- notes/items/arxiv-org-abs-2104-08663.md: BEIR measures the unlabelled share of each retriever's top 10 (Hole@10) and relabels one dataset to show the bias
- notes/items/doi-org-10-1145-2950290-2950361.md: a test selector scored against another selector measures disagreement, not misses; use the tests that failed in a full run (the case to avoid)
- notes/items/arxiv-org-abs-2307-00714.md: SecretBench mined its candidates with two compared tools' regexes, which the authors admit favours those tools' recall (the case to avoid)
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB keeps only tests one fixer agent can pass, then scores review tools with that same fixer, biasing the set toward what it can fix (the case to avoid)
- notes/items/gh-scaleapi-swe-bench-pro-os.md: a hard subset of tasks two of five model families fail may overstate gaps on those models (the case to avoid; unmeasured)
- notes/items/aclanthology-org-2026-findings-acl-1976.md: a difficulty filter that keeps bugs evading one model's suites tunes difficulty to that model; filter with a different model or keep filtered items out of the audit split (unmeasured)
- notes/items/arxiv-org-abs-2504-21798.md: bugs kept only when the existing suite catches them are bugs that suite finds, so they say nothing of hardness for another tester (the note's reading, unmeasured)
- notes/items/arxiv-org-abs-2609-35841.md: a bug planter from the scored tester's model lineage may share its blind spots; plant with another (unmeasured)
- notes/items/arxiv-org-abs-2504-21798.md, notes/items/gh-swe-bench-swe-smith.md: bugs kept only when the existing suite catches them are bugs that suite finds, so they say nothing of hardness for another tester (the note's reading, unmeasured)
- notes/items/doi-org-10-1145-2950290-2950361.md: a selector scored against another selector measures disagreement, not misses; use the tests that failed in a full run (the case to avoid)
- notes/items/arxiv-org-abs-2307-00714.md: SecretBench mined its candidates with two compared tools' regexes, which the authors admit favours those tools' recall (the case to avoid)
- notes/items/arxiv-org-abs-2603-23448.md: c-CRAB keeps only tests one fixer agent can pass, then scores review tools with that same fixer, biasing the set toward what it can fix (the case to avoid)
- notes/items/gh-scaleapi-swe-bench-pro-os.md: a hard subset of tasks at least two of five model families fail likely overstates gaps on those models (the case to avoid; unmeasured)
- notes/items/aclanthology-org-2026-findings-acl-1976.md: a difficulty filter that keeps bugs evading one model's suites tunes difficulty to that model; filter with a different model or keep filtered items out of the audit split (unmeasured)
- notes/items/arxiv-org-abs-2504-21798.md: bugs kept only when the existing suite catches them are bugs that suite finds, so they say nothing of hardness for another tester (the note's reading, unmeasured)
- notes/items/github-blog-2026-01-14-reviewbench-an-open-benchmark-for-ai-code-review.md: ReviewBench labels each system's unmatched findings afterwards, so augmented recall's denominator depends on the system: a diagnostic, not a ranking (unmeasured)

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
