---
name: Picking the best of many comparisons inflates its score
aliases: [multiple comparisons, selection noise, winner's curse, repeated looks, false promotion]
kind: principle
parent: small-gaps-need-intervals
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: search-from-an-archive, type: bounds, why: "an archive's best is chosen among many variants, so its score carries selection noise"}
  - {to: regularize-search-moves, type: overlaps, why: "shared: accepting gains inside noise promotes chance wins; differs: that one constrains each step of a search, not only the final pick"}
---
When many variants are compared, in one round, across rounds, or by rechecking each until it looks good, chance wins add up, so the best looks better than it is. A test sized for one comparison does not cover this.

## Implementations
- notes/items/arxiv-org-abs-2010-06595.md: the note author infers that several one-change variants per round add up chance wins, which the paper's single-comparison power analysis does not address (unmeasured)
- notes/items/arxiv-org-abs-2608-13867.md: retrying a flaky verifier until it passes, without counting attempts, is best-of-n selection on noise (unmeasured)
- notes/items/arxiv-org-abs-2609-23570.md: keeping the memory record with the best uplift on a reference solver inflates that uplift, so transfer is reported on five held-out solvers (unmeasured)
- notes/items/arxiv-org-abs-2611-03384.md: an agent proposes trading rules at times it picks from past data, drops weak ones and watches good ones until significant; the gate bounds the chance of ever promoting a null rule
- notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md: optional best-of-N runs parallel editors under forced strategy hints and keeps the highest raw pass rate, with no significance test (the case to avoid)
- notes/items/arxiv-org-abs-2103-03098.md: a search that adapts to what it is scored on leaks held-out sets resampled each generation, so promotion and audit sets stay fixed (the note's concern, unmeasured)
- notes/items/arxiv-org-abs-2505-15055.md: choosing evaluation items by statistics from the same runs later scored on them is selection on the outcome and inflates gains; compute item statistics on other runs (unmeasured)
- +4 more like these: notes/items/gh-stanford-iris-lab-meta-harness.md (avoid); notes/items/arxiv-org-abs-2103-03098.md (hundreds of contestants need correction); notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md (test-set selection; avoid); notes/items/arxiv-org-abs-2610-36774.md (unmeasured)
- notes/items/gh-anthropics-claude-code-security-review.md: a security-review action runs once per PR by default and warns that re-runs raise false positives (unmeasured)
- notes/items/arxiv-org-abs-2610-34027.md: check validation-to-test agreement before trusting selection in an optimisation loop; where it is near zero, selection fits noise (unmeasured)
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the note warns that several one-change variants each tested against one champion are several tests, so alpha is divided by the variant count (unmeasured)
- notes/items/evanmiller-org-sequential-ab-testing-html.md: the note links peeking to reruns: retrying until the wanted outcome appears inflates it, so reruns stay a fixed, capped number of looks and N is never extended (inferred)
- notes/items/gh-anative-lab-evoagentx.md: EvoAgentX's MAP-Elites keeps a config after one noisy score, with no repeat or significance test, which the note says admits lucky configs (the case to avoid, unmeasured)
- notes/items/gh-cryer-agent-eval.md: blocking when either McNemar or a bootstrap interval fires gives two chances at a false positive, so the real alpha exceeds the stated 0.05; keep one pre-registered test (unmeasured)
- notes/items/gh-moonriver0922-dsai6707-pace.md: PACE tests many pairs each generation with per-pair percentile bootstrap intervals and no correction; the authors note no simultaneous or anytime-valid guarantee
- notes/items/aclanthology-org-p18-1128.md: several one-change variants tested against one champion pass by luck more often as their number grows; use Bonferroni per round or one split as screen and another as the single confirmatory test (unmeasured)
- notes/items/arxiv-org-abs-2210-01948.md: peeking at accumulating data and stopping when it looks good breaks fixed-sample p-values; anytime-valid evidence measures stay valid at any stopping time (survey claim, unmeasured)
- notes/items/arxiv-org-abs-2210-01948.md: e-hacking: trying many betting strategies or tuning lambda on the same data and reporting the best invalidates the test, so the bet is fixed before the outcome (unmeasured)
- notes/items/gh-gostevehoward-confseq.md: e-values multiply across independent batches and can be averaged across variants, a way to carry evidence across rounds instead of rerunning fixed-n tests (inferred; not in the repo)
- sources/repos/Kaleidophon__deep-significance.md: ASO raises its confidence level by (1 - level)/M for M comparisons, milder than the README's divide-by-M Bonferroni description (code differs from docs, unmeasured)
- sources/repos/gepa-ai__gepa.md: the optimizer skill warns the chosen candidate is a max over noisy validation scores (a selected 0.87 against runner-up 0.60 and median 0.57) and asks for a separate held-out test score (unmeasured)
- sources/repos/skillberry-ai__cap-evolve.md: docs/HONEST_EVAL.md: the acceptance bar is delta > k·SE, not delta > 0, because a search screening many candidates banks the best-looking one's luck while the val curve climbs (unmeasured)
- sources/repos/stanfordnlp__dspy.md: with a non-deterministic metric, demo bootstrapping keeps whichever traces happened to pass on that run, so the chosen demos reflect metric noise as much as program quality (unmeasured)

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility, as a child of small-gaps-need-intervals (adds the many-comparisons mechanism); best-of-archive-climbs-on-noise attached
- 2026-11-16 b11: cross-fit-select-and-score (technique) attached from Repairs for Whom; statement unchanged
- 2026-11-16 b18: refined with Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b18: refined with VibeMemBench; statement unchanged
- 2026-11-16 f-b18: holm-across-round-comparisons (technique) attached from codeprobe, DreamBench-SWE and Token Reduction Is Not Cost Reduction (verifier b18: missed item); statement unchanged
- 2026-11-16 b20: refined with PROMOTE; statement widened from one round to across rounds and repeated looks, since the source measures inflation from monitoring and adaptive births; three findings and three techniques attached
- 2026-11-16 f-b19: greedy-argmax-beat-structured-gate (evidence-) dropped (verifier b19: the gate tested had no many-comparisons correction); statement unchanged
- 2026-11-16 b21: refined with the AHE repo; statement unchanged
- 2026-11-16 b21: overlaps relation to regularize-search-moves added; statement unchanged
- 2026-11-16 b21: refined with DSH harness evolution; statement unchanged
- 2026-11-16 b21: adoptions-on-flat-test-scores (evidence+) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b21: selected-adapter-fell-on-test (evidence+) attached from Hermit; statement unchanged
- 2026-11-16 f-b20: anytime-valid-gate-low-power (evidence-) dropped; its power cost moved to the Sources line of funded-candidate-wealth (verifier b20: it limits the remedy, not the claim); statement unchanged
- 2026-11-16 b22: Sources line on holm-across-round-comparisons from deep-significance; statement unchanged
- 2026-11-16 b23: apparent-win-decayed-on-remeasure (evidence+) attached from cap-evolve; statement unchanged
- 2026-11-16 b23: fold-check-before-keeping (technique) attached from DSPy; statement unchanged
- 2026-11-16 b25: refined twice with Accounting for Variance in ML Benchmarks; statement unchanged
- 2026-11-16 b26: refined with PSN-IRT; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 2 lines counted
- 2026-11-16 b27: more-adaptive-rounds-wider-val-test-gap (evidence+) attached from the batched GEPA paper; statement unchanged
- 2026-11-16 b27: refined with the batched GEPA paper; statement unchanged
- 2026-11-16 b32: refined with the Meta-Harness repo (counted line); statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 b63: merge-config-winners-within-seed-noise and val-test-correlation-near-zero (evidence+) attached and refined with the GEPA merge diagnostic; statement unchanged
- 2026-11-16 b67: refined with Evan Miller's sequential A/B testing post; statement unchanged
- 2026-11-16 b67: refined with Evan Miller's sequential A/B testing post; statement unchanged
- 2026-11-16 b67: refined with EvoAgentX; statement unchanged
- 2026-11-16 b68: refined with agent-eval; statement unchanged
- 2026-11-17 b68: refined with PACE; statement unchanged
- 2026-11-17 b72: wald-two-boundary-stop (technique), sequential-futility-test-kept-error-saved-sample and sequential-sign-test-fewer-pairs (evidence+) attached from SPRT-z; statement unchanged
- 2026-11-17 b76: refined with the Hitchhiker's Guide to significance testing; statement unchanged
- 2026-11-17 b76: refined with the game-theoretic statistics survey; statement unchanged
- 2026-11-17 b76: second line from the game-theoretic statistics survey (e-hacking); statement unchanged
- 2026-11-17 b77: refined with confseq; statement unchanged
- 2026-11-17 b78: peeked-interval-missed-16-percent (evidence+) attached from CELEUS; statement unchanged
- 2026-11-17 b95: search-best-overstates-remeasured (evidence+) attached from the Reef repo study; statement unchanged
- 2026-11-17 b97: refined with deep-significance; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the GEPA repo study; statement unchanged
- 2026-11-18 b155: reevaluating-winner-trades-quality (evidence+) attached from the lineage-is-memory repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the cap-evolve repo study; statement unchanged
- 2026-11-18 b157: refined with the DSPy repo study; statement unchanged
