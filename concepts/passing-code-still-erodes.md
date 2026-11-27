---
name: Passing code can still erode
aliases: [code sloppiness, verbosity and erosion]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "keep-detectors-out-of-the-objective", type: "supports", why: "optimizing a structure proxy such as line count directly risks gaming it; a validated maintainability measure can still be a product requirement"}
  - {to: "deterministic-baseline-first", type: "borrows_from", why: "a structure measure can be plain code where it meets the need, validated as a proxy"}
  - {to: pass-rate-hides-code-efficiency, type: overlaps, why: "shared: a pass rate hides a quality of code that passes; differs: this one is structure growing verbose across iterations, that one is how fast the passing code runs"}
---
Agent code can pass its tests while growing verbose and tangled, so a pass rate can hide it. Where maintainability matters, assess it suitably; structure measures are optional proxies, validated and with limits visible.

## Implementations
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench scores passing agent checkpoints by verbosity and erosion, not by a model judge
- notes/items/arxiv-org-abs-2607-18161.md: TRIM defines slop by behaviour, as lines of a passing patch that can be deleted while it still passes its tests, left over from failed attempts
- notes/items/gh-sprocketlab-slop-code-bench.md: verbosity as a ratio rewards padding with unflagged lines, so report raw clone lines beside it (unmeasured)
- bound: notes/items/gh-sprocketlab-slop-code-bench.md: on small modules a function rarely passes complexity 10, so erosion may always read 0 and cannot select; check it varies between variants that tie on the pass rate first (inferred)
- notes/items/lucumr-pocoo-org-2026-6-23-the-coming-loop.md: each loop round adds a small fallback instead of making the bad state impossible, so code looks more robust but grows less understandable; hands-off runs are said to be worse than supervised work (opinion, unmeasured)
- notes/items/parsimony-lasu-dev.md: Parsimony reports code added per fix, recomputed from published benchmark patches, beside the solve rate, since benchmarks do not penalize oversized fixes
- notes/items/arxiv-org-abs-2603-13428.md: passing patches misplaced a check, deleted an API, or degraded a typed field and duplicated 35 lines (hand-picked)
- notes/items/arxiv-org-abs-2603-13428.md: check duplicated helpers by code (duplicate-block counts, new exports against the interface), not tests (unmeasured)
- +5 more like these: notes/items/gh-mrzoyo-deslop-gpt.md (unmeasured); notes/items/arxiv-org-abs-2608-03392.md (fixes pile up as rules; measure structural cost, unmeasured); notes/items/arxiv-org-abs-2603-27745.md (dual functional and structural oracle); notes/items/gh-scanaislop-aislop.md (scanner for agent leftovers); notes/items/arxiv-org-abs-2603-03823.md (SWE-CI scores maintainability as pass counts over up to 20 CI rounds toward a future suite, since one snapshot run cannot tell a brittle fix from a clean one)
- notes/items/ona-com-stories-knip-automation.md: scheduled agents remove dead code, said to waste agent tokens and add context noise (unmeasured)
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: dead code is said to make agent sessions longer and dearer (unmeasured)
- +1 more from lanes b39-b42 (listed without their own line): notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md (dead-code CI gate, unmeasured)
- notes/items/arxiv-org-abs-2603-24755.md: SlopCodeBench paper: the agent extends its own code across checkpoints from a black-box spec, scored on code shape beside correctness
- notes/items/gh-skylenage-ai-swe-ci.md: SWE-CI's released code defines pylint and maintainability-index scorers that nothing calls, so its 'maintainability' is only a pass-count trajectory (the case to avoid)
- bound: notes/items/gh-sverweij-dependency-cruiser.md: module structure is a weak proxy for correct behaviour; keep a structural score secondary until a run shows it separates good from bad output (unmeasured)
- bound: notes/items/gh-kucherenko-jscpd.md: in tests some repetition is deliberate, so a hard zero-duplication rule may push agents toward over-abstracted helpers (inferred, unmeasured)
- notes/items/gh-sverweij-dependency-cruiser.md: module structure is a weak proxy for correct behaviour; keep a structural score secondary until a run shows it separates good from bad output (unmeasured)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: pass/fail rewards do not punish poor structure, so nothing pushes against bad design (unmeasured)
- notes/items/knip-dev-features-production-mode.md: code reached only by a builder's own tests counts as dead surface, a cheap deterministic measure of agent-built code (proposal, unmeasured)
- notes/items/arxiv-org-abs-2601-20109.md: the study's claim that merge success hides a second axis; it counts new static-analyzer issues on merged agent bug-fix PRs, normalized by churn
- notes/items/gh-arieslab-jnose.md: JNose's per-smell syntax-tree checks (assertion roulette, eager test, duplicated setup) could grade test design deterministically beside the kill score; one visitor class per smell, one row per instance with line range (unmeasured)
- notes/items/gh-jhonatanmizu-snuts-js.md: SNUTS.js's 15 detectors, each a pure function from syntax tree to line ranges with its own fixture test, suggest a small smell check logged beside the mutant-kill score on every test-designer output (unmeasured)
- notes/items/arxiv-org-abs-2410-12468.md: measure quality change on the diff itself, since a per-line ratio over a whole touched file barely moves for a 6-line patch in a 700-line file (unmeasured)
- notes/items/arxiv-org-abs-2601-21276.md: agents duplicating code by meaning is silent technical debt that line and complexity metrics miss and reviewers do not push back on (the authors' framing, unmeasured)
- bound: notes/items/arxiv-org-abs-2604-06373.md: a pilot on generated projects under 1k lines gave almost no design findings, so the signal may need larger projects to appear (pilot, unquantified)
- notes/items/gh-marabesi-smelly-test.md: log a deterministic test-smell count (conditional logic, sleeps) per generated test file beside mutant kill rate, which stays the primary grade, since smells link weakly to defects (proposed)
- sources/repos/SKYLENAGE-AI__SWE-CI.md: SWE-CI judges agents on staying correct across up to 20 CI rounds, since good maintenance also lowers the cost of staying correct later (design rationale, unmeasured)
- sources/repos/SprocketLab__librarydesignbench.md: each trial scores pass rate squared times the mean of four static size ratios against the reference, each capped at 1.0, so passing dominates and only code no longer than the reference earns full simplicity (unmeasured)
- sources/repos/SprocketLab__slop-code-bench.md: an anti_slop prompt listing gotchas (abnormal defensive try/catch, casts, single-use variables, trivial wrappers) runs as one arm beside just-solve and plan-first prompts (unmeasured in the repo)

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b12: unneeded-tool-passed-every-review (evidence+) and one-off-duplicate-test-scan (technique) attached; statement unchanged
- 2026-11-16 b13: refined with TRIM; removable-lines-in-passing-patches (evidence+), minimise-patch-by-removal and flag-files-outside-target-paths (techniques) attached; statement unchanged
- 2026-11-16 b14: pass-and-quality-moved-apart (evidence+) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: count-leftover-scratch-lines (technique) attached from the SlopCodeBench post; statement unchanged
- 2026-11-16 b15: refined with the SlopCodeBench repo study; erosion-rose-in-most-trajectories attached; statement unchanged
- 2026-11-16 b15: bounded with the SlopCodeBench repo study; statement unchanged
- 2026-11-16 b15: dead-surface-delta (technique) attached from knip; statement unchanged
- 2026-11-16 b15: refined with Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b15: refined with Parsimony; more-code-solves-more and footprint-misreads-crafted-edits (evidence-) and net-syntax-units (technique) attached; statement unchanged
- 2026-11-16 b16: open-process-patches-larger (evidence+) attached from the program-repair agent trajectory study; statement unchanged
- 2026-11-16 b26: refined with SWE-Milestone; statement unchanged
- 2026-11-16 b26: refined with NITR; statement unchanged; tests-pass-structure-fails (evidence+) and three techniques attached
- 2026-11-16 b30: refined with the self-evolving coding agents survey (counted line); SlopCodeBench gloss shortened for room (some detail cut); statement unchanged
- 2026-11-16 f-b26: verifier b26 (log 3305): Ronacher line's claim that hands-off runs are worse than supervised work, cut unlogged in b26, restored; Parsimony gloss reworded for room, content kept; statement unchanged
- 2026-11-16 b34: Implementations line from the CodeScene refactoring case (counted in the overflow); statement unchanged
- 2026-11-16 b37: refined with deslop (counted line); negative-change-budget (technique) attached; statement unchanged
- 2026-11-16 b38: refined with aislop (counted line); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: reachability-cleanup-removed-28k-lines (evidence+), rerun-dead-code-scan-until-clean and drop-test-entries-from-reachability (technique) attached from the Sentry dead-code talk; refined (counted line); statement unchanged
- 2026-11-16 b40: refined with Ona's Knip automation post (overflow line); statement unchanged
- 2026-11-16 b40: refined with Uber's AutoClean post (overflow line); statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 b50: refined with SWE-CI (counted line); human-oracle-wins-maintainability-index attached; statement unchanged
- 2026-11-16 b51: refined with the SlopCodeBench paper; Sources lines on five attached items; statement unchanged
- 2026-11-16 b53: refined with the SWE-CI repo; statement unchanged
- 2026-11-16 b53: bounded with dependency-cruiser; statement unchanged
- 2026-11-16 b57: bound from jscpd; statement unchanged
- 2026-11-16 f-b53: dependency-cruiser line no longer a bound (verifier b53, log 8070): the caution agrees with tracking structure beside the pass rate; human-oracle-wins-maintainability-index hedged from the SWE-CI repo (verifier b53, missed item at log 8055); statement unchanged
- 2026-11-16 b60: refined with slopcheck-deslop and the HumanLayer essays; four findings (one evidence-) and two techniques attached; statement unchanged
- 2026-11-16 b61: refined with knip's production mode docs; statement unchanged
- 2026-11-16 b64: code-health-predicted-review-tokens (evidence+) attached from the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b64: batch-fix-degraded-health-more (evidence+) attached from the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b64: complexity-smells-predict-fix-cost (evidence+) attached from the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b66: refined with the post-merge quality study of agent PRs; statement unchanged
- 2026-11-17 b70: refined with JNose; statement unchanged
- 2026-11-17 b70: refined with SNUTS.js; statement unchanged
- 2026-11-17 f-b64: file-size-absorbed-health-effect attached as evidence- beside code-health-predicted-review-tokens (verifier b64, logs 9898, 9899): the structure score added nothing once file size was controlled; statement unchanged
- 2026-11-17 f-b64: complexity-smells-predict-fix-cost detached (verifier b64, log 9902), moved to code-structure-sets-agent-cost; statement unchanged
- 2026-11-17 f-b66: 2601-20109 line removed (verifier b66, log 10254): the study's claim and method are the attached merged-agent-fixes-add-static-issues; statement unchanged
- 2026-11-17 b74: refined with the SWE-bench Verified patch audit; static-quality-deltas-tiny-per-line attached as evidence- (single patches, diluted measure); statement unchanged
- 2026-11-17 b74: refined with the agent PR redundancy study; agent-human-pr-metrics-similar attached as evidence-; statement unchanged
- 2026-11-17 b74: refined with the AI commit debt study; ai-commits-introduced-issues, ai-issues-survive-at-head (evidence+) and ai-commits-net-issue-balance (evidence+ and evidence-: smells fixed about as often as added) attached; statement unchanged
- 2026-11-17 b75: evidence attached from the agent-versus-human testing PR study; statement unchanged
- 2026-11-17 f-b74: verifier b74 (log 11426): Implementations line removed; the item is the count-introduced-static-findings technique already attached here
- 2026-11-17 b79: working-agent-projects-carried-design-issues and agent-project-issues-duplication-complexity (evidence+) attached, and a bound line added, from the design-issues study of AI IDE-built projects; statement unchanged
- 2026-11-17 b80: refined with smelly-test; statement unchanged
- 2026-11-17 f-b75: agent-prs-add-tests-skip-cleanup detached and dropped (verifier b75, log 11571): it measures per-PR test edits, not erosion; statement unchanged
- 2026-11-17 b104: Implementations line from the SWE-CI repo study; statement unchanged
- 2026-11-17 b105: refined with the LibraryDesignBench repo study; statement unchanged
- 2026-11-17 b105: refined with the SlopCodeBench repo study (structure metrics; anti-slop prompt arm); statement unchanged
- 2026-11-17 f-b105: slop-code-bench repo metrics line removed (verifier b105, log 15097): mass and high-complexity share are erosion-and-verbosity-metrics' statement from this repo; the churn ratio moved there as a Sources line; statement unchanged
- 2026-11-17 b120: agent-debt-differed-density-did-not (evidence+) attached from the MSR Mining 2026 replication repo; statement unchanged
- 2026-11-17 f-b124: overlaps relation to the new idea pass-rate-hides-code-efficiency (verifier b124, log 17289); statement unchanged
- 2026-11-17 b131: Implementations line from the advanced-context-engineering repo study
- 2026-11-18 f-b131: humanlayer__advanced-context-engineering-for-coding-agents line removed (verifier b131, log 18147): same wsff.md claim from the same repository now on the idea twice
- 2026-11-18 c: code-structure-sets-agent-cost demoted to finding code-structure-sets-agent-cost, attached here ("In one observational study, the structure of the code ... predicted what a review-and-fix pass spent" is a measured result; it supports passing-code-still-erodes's "track structure with a deterministic measure beside the pass rate".)
- 2026-11-18 c: agents-add-more-test-doubles demoted to finding agents-add-more-test-doubles, attached here ('add tests, and test doubles in them, more often... harm is unmeasured' is an observed rate, not a decision; it is one way 'agent code can pass its tests while' weak checking hides behind 'a pass rate'.)
- 2026-11-18 c: agents-skip-test-cleanup demoted to finding agents-skip-test-cleanup, attached here ('add tests more often... but modify or delete existing ones less' is a measured pattern; the decision it informs (track what a pass rate hides beside it) is decided by 'a pass rate hides it. Track structure... beside the pass rate'.)
- 2026-11-18 c: healthy-code-breaks-less demoted to finding healthy-code-breaks-less, attached here ("Refactoring edits by medium-size models broke healthier single-file code less often" is a measured result, not a rule; it supports passing-code-still-erodes's point that code structure matters beside the pass rate ("Track structure with a deterministic measure").)
- 2026-11-27 evaluation closeout: relation why (to keep-detectors-out-of-the-objective) revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); relation why (to deterministic-baseline-first) revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal passing-code-still-erodes@evaluation-walkthrough-2026-11-27; statement replaced
