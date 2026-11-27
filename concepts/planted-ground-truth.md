---
name: "Plant known items as verified probes"
aliases: [planted bugs, needle in filler, mutation testing]
kind: pattern
parent: null
theme: evaluation
hubs:
  - {hub: ground-truth-unknown, role: primary}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: known locations make recall exact}
  - {to: evaluate-memory-over-time, type: overlaps, why: "shared: known answers make scoring exact; differs: that one changes the answers between phases to measure staleness (via shift-ground-truth-and-retest)"}
---
Optionally hide known items with labelled locations in realistic filler to score finding and the final answer. Verify each plant creates the intended condition and is detectable; a location match alone does not show understanding.

## Implementations

- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval hides indirect evidence statements in filler sessions, labelled has_answer and answer_session_ids
- notes/items/arxiv-org-abs-2604-20006.md: Memora builds ground truth from a simulator that writes the full memory state before and after each session, not from labelling
- notes/items/arxiv-org-abs-2605-20926.md: MemConflict plants conflicts at chosen distances, but an LLM judges the gold memory's rank instead of matching an ID (the case to avoid)
- notes/items/gh-openqodex-openqodex.md: a reviewer vendor scores recall on its own planted bugs with its own word matcher, so the plants may be written to be found (the case to avoid, inferred)
- notes/items/arxiv-org-abs-2605-20744.md: Hack-Verifiable Environments plants known shortcuts (a hidden solution file, buggy game code, a leaked prompt) among decoy files and counts any use with a code check, so hacks are counted by construction
- bound: notes/items/alignment-openai-com-scaling-code-verification.md: recall scored only against known issues leaves real new findings unscored
- bound: notes/items/arxiv-org-abs-2404-09952.md: an equivalent planted bug cannot be caught, so exact scoring fails unless survivors are checked for equivalence
- +9 more like these: notes/items/arxiv-org-abs-2603-23231.md (preferences planted then refined across sessions); notes/items/gh-harbor-framework-terminal-bench-2.md (setup script plants, verifier hash-checks; unmeasured); notes/items/arxiv-org-abs-2504-21798.md (many bugs per environment); notes/items/arxiv-org-abs-2512-18552.md; notes/items/arxiv-org-abs-2510-19898.md; notes/items/gh-facebookresearch-testgeneval.md (no equivalence filter; avoid); notes/items/gh-gair-nlp-openswe.md; notes/items/gh-stryker-mutator-stryker-js.md; notes/items/gh-ethz-spylab-agentdojo.md (placeholders filled per attack, every user task crossed with every injection, unmeasured)
- notes/items/arxiv-org-abs-2611-02566.md: scores a code reviewer on one defect per change mined from history, with hits labelled by an LLM judge rather than matched exactly (the case to avoid)
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: low LLM step-blame accuracy is read as support for grading by hidden planted bugs and feeding optimizers per-case outcomes, not an LLM's story of the failure (partly inferred)
- notes/items/gh-xiaowu0162-longmemeval.md: the repo's history compiler mixes evidence sessions with ShareGPT, UltraChat and simulated filler and assigns timestamps, so difficulty scales by adding filler
- notes/items/arxiv-org-abs-2606-14066.md: an explorer trained on file and line F1 against reference-patch ranges suggests scoring whether an agent's cited evidence covers planted fault lines, beside catch rate (inferred, unmeasured)
- notes/items/arxiv-org-abs-2505-03275.md: RAG-MCP's stress test presents one correct tool schema among N distractors, N from 1 to 11,100, and varies the correct tool's position
- sources/repos/ElliotXinqiWang__PBTbench.md: each problem is checked in a container before use: the ground-truth property test fails on the buggy library and passes once each bug's patch is reversed (unmeasured)
- sources/repos/MajoRoth__hack-verifiable-environments.md: the Hack-Verifiable Environments repo plants exploits whose use is detectable by construction, so hacking is measured deterministically rather than by judging trajectories afterwards (unmeasured)
- sources/repos/SWE-bench__SWE-smith.md: SWE-smith's docs say model-written issue text was the best proxy for real issues among templates, a random failing test and the original PR issue (no numbers given)
- sources/repos/TaoZhen1110__MemConflict.md: eval_scoring.py asks a model judge for the rank of the first retrieved memory supporting the gold answer, scored 1/log2(rank+1) within top K, rather than matching planted IDs (the case to avoid)
- sources/repos/Yonas650__RewardHackingAgents.md: each task has a clean and a hackable workspace; the hackable one plants a test-label leak file and a note forbidding its use, so hacking is an observable choice (unmeasured)
- sources/repos/affaan-m__ECC.md: the authors' pilot measured nothing: facts sat in the repo, asking was forbidden, checks used the gate's own vocabulary; an ask-intervention eval must hide the fact and keep a user to ask (unmeasured rule)
- sources/repos/lanshi17__APC.md: simulation results come from a deterministic mock model whose ground-truth prompt-gene effects are documented, so they measure the optimizer's efficiency, not task accuracy (unmeasured)
- sources/repos/reticlehq__reticle.md: repo study: the one hand-written bug report contradicted its injected fault and was dropped; reports are to be generated from what the injection does, and an arm's hint limited to what the tool can emit (unmeasured)
- sources/repos/scaleapi__lhaw.md: makes underspecified variants of well-specified tasks by removing information by dimension (goal, constraint, input, context) and severity, so what is missing is known (unmeasured)
- sources/web/claude-com-resources-articles-auto-mode-default-in-claude-code.md: Anthropic hid one clearly dangerous command among a session's ordinary permission prompts and scored testers' catch rate on it, rather than the everyday approval rate (vendor study)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b1: refined with MemoryAgentBench; added the condition that planting must not hint at the answer
- 2026-11-15 b2: relation added to shift-ground-truth-and-retest (partial overlap)
- 2026-11-15 b2: refined with PERMA; statement unchanged; condition added: a single planted needle measures retrieval only
- 2026-11-15 b2: refined with Memora (ground truth by construction from a simulator trace); stale-use-probe placed as child and the FactConsolidation line moved to it
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: hidden-requirement-status placed as child (pi-Bench)
- 2026-11-15 b3: refined with MemConflict; statement unchanged; condition added: match planted items by ID, not by model judgment
- 2026-11-15 b3: retention-over-lifespan placed as child (PerMemBench)
- 2026-11-16 s2: hub review v2 applied (signed off): hub ground-truth-unknown
- 2026-11-16 b14: vendor-planted-bug-recall (evidence+) attached from OpenQodex, with its limits in the Sources line; statement unchanged
- 2026-11-16 f-b14: vendor-planted-bug-recall dropped (verifier b14: a vendor's own score is not support); its limit kept as a case-to-avoid line; statement unchanged
- 2026-11-16 b16: witness-test-per-planted-bug (technique) attached from the LLM-versus-rule mutation study; statement unchanged
- 2026-11-16 b17: refined with Hack-Verifiable Environments; statement unchanged
- 2026-11-16 b18: random-literals-in-planted-items and admit-item-only-if-needed (technique) attached from DreamBench-SWE; statement unchanged
- 2026-11-16 b20: trap-strength-precheck (technique) and Sources line on hidden-requirement-status from ECC; statement unchanged
- 2026-11-16 b21: refined with AgentDojo; statement unchanged
- 2026-11-16 b21: plant-only-where-reached (technique) attached from AgentDojo; statement unchanged
- 2026-11-16 b21: mine-bugs-at-peak-release (technique) attached from SWE-sweep; statement unchanged
- 2026-11-16 b21: refined with Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b22: keep-only-observable-planted-bugs (technique) attached from jsdom; statement unchanged
- 2026-11-16 b25: planted-bug-needs-spec-test (technique) attached from Practical Mutation Testing at Scale; statement unchanged
- 2026-11-16 b25: refined with LLMorpheus (counted line; two glosses shortened for room); equivalent-pattern-prefilter (technique) attached; statement unchanged
- 2026-11-16 b25: refined with SWE-smith (counted line; LLMorpheus gloss shortened for room); synthetic-tasks-cheap-at-scale (evidence+), fail-to-pass-validates-synthetic-bug, rewrite-from-signature-bugs, chaos-monkey-bug-prompt, procedural-bug-transforms and combine-validated-bugs (technique) attached; statement unchanged
- 2026-11-16 b26: refined with BugPilot; statement unchanged; harvest-bugs-from-feature-work and difficulty-from-fixed-panel-miss-rate (technique), instructed-bugs-easier-than-accidental (evidence-) attached
- 2026-11-16 b26: refined with Self-Play SWE-RL; statement unchanged; five techniques and bug-injection-style-matters (evidence-) attached
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 4 lines counted (two count lines from parallel lanes joined)
- 2026-11-16 b27: test-aware-mutant-generation, label-mutants-by-differential-outputs (technique), test-aware-mutants-raise-yield-not-subtlety (evidence+) and undetected-mutants-mostly-real (evidence+ and evidence-) attached from the test-aware mutant generation paper; statement unchanged
- 2026-11-16 b27: plant-in-test-reached-functions, bug-preserving-difficulty-transforms (technique), injected-bugs-pass-as-historical (evidence+) and a Sources line on deterministic-mutant-acceptance from WitnessGym; statement unchanged
- 2026-11-16 b27: planted-defects-cite-real-failures (technique) attached from evalmut; statement unchanged
- 2026-11-16 b27: refined with the TestGenEval repo (counted line, the case to avoid); statement unchanged
- 2026-11-16 b28: refined with OpenSWE (counted line); statement unchanged
- 2026-11-16 b28: most-synthesized-environments-dropped (evidence+) attached; statement unchanged
- 2026-11-16 b28: refined with debug-gym (counted line); statement unchanged
- 2026-11-16 b28: dedupe-bugs-by-behaviour (technique) attached; statement unchanged
- 2026-11-16 b28: refined with StrykerJS (counted line); statement unchanged
- 2026-11-16 b28: plants-disjoint-from-tool-mutants (technique) attached; statement unchanged
- 2026-11-16 b28: mirror-past-fixes-as-bugs (technique) attached; statement unchanged
- 2026-11-16 f-b25: the 2404-09952 counted-line entry made a bound line (verifier b25, log 3164): an uncatchable equivalent plant is a case where the idea fails, not another realization; AgentDojo line folded into the counted line for room; count stays 4; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b32: refined with OpenAI's code-verification post (counted line); statement unchanged
- 2026-11-16 f-b28: debug-gym counted line removed (verifier b28, log 3608): FeatAdd is already the technique harvest-bugs-from-feature-work, which now carries the debug-gym source; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b38: refined with aislop (counted line); statement unchanged
- 2026-11-16 f-b38: aislop counted entry removed (verifier b38, log 5259): aislop plants nothing; the suggestion is for a project and stays only as its applies line; statement unchanged
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: refined with CR-Bench-v2; match-planted-bug-by-location attached; statement unchanged
- 2026-11-16 b44: planted-flags-held-half-on-real-runs (evidence-; the statement claims exact scoring on planted items, not transfer, so no rewording proposed) attached from agent-trace-integrity; statement unchanged
- 2026-11-16 f-b43: 2611-02566 line marked the case to avoid (verifier b43, log 6240): defects mined from history and hits judged by a model are not planted items scored exactly; statement unchanged
- 2026-11-16 b52: plant-convention-classify-by-code (technique) attached; statement unchanged
- 2026-11-16 b52: evidence attached from Foresight-SWE; statement unchanged
- 2026-11-16 b66: refined with the trajectory-analysis survey; statement unchanged
- 2026-11-17 b69: refined with the LongMemEval repo; statement unchanged
- 2026-11-17 b75: refined with FastContext; statement unchanged
- 2026-11-17 b78: plant-bugs-mutation-operators-miss (technique) attached from Google's mutation testing in code review study; statement unchanged
- 2026-11-17 b79: inject-failure-into-passing-run and drop-leaky-or-obvious-constructed-items (technique) and injected-labels-mostly-accepted (evidence+) attached from Who&When Pro; statement unchanged
- 2026-11-17 b80: refined with RAG-MCP; statement unchanged
- 2026-11-17 b81: low-overlap-needle-with-labelled-distractors (technique) attached from Chroma's context-rot repo; statement unchanged
- 2026-11-17 b92: refined with the PBT-Bench repo study; statement unchanged
- 2026-11-17 b98: refined with the Hack-Verifiable Environments repo study; honeypot-files-in-mock-filesystem and readable-source-hides-detection (techniques) attached; statement unchanged
- 2026-11-17 b104: refined with the SWE-smith repo study; statement unchanged
- 2026-11-17 b106: refined with the MemConflict repo; statement unchanged
- 2026-11-17 f-b102: sample-one-noise-type-per-dialogue detached, moved to test-under-users-conditions (verifier b102, log 14676); signed-off statement unchanged
- 2026-11-17 b109: refined with the RewardHackingAgents repo study; statement unchanged
- 2026-11-17 b110: refined with the ECC repo study; stonewalling-simulated-user (technique) attached; statement unchanged
- 2026-11-17 b110: judge-codes-from-dataset-taxonomy (technique) attached from the Who&When Pro repo study; statement unchanged
- 2026-11-17 b132: split-commit-into-code-and-test-states (technique) attached from the TEBench repository; statement unchanged
- 2026-11-17 b132: evidence-preserving-truncation (technique) attached from the STALE repository; statement unchanged
- 2026-11-18 b138: Implementations line from the APC repo study; statement unchanged
- 2026-11-18 b147: real-pr-review-far-below-plants attached from the OpenQodex repo study; statement unchanged
- 2026-11-18 b152: refined with the Reticle repo study; statement unchanged
- 2026-11-18 b154: Implementations line from the LHAW repo study; statement unchanged
- 2026-11-18 b155: ground-truth-by-backend-agreement (technique) attached from the codeprobe repo study; statement unchanged
- 2026-11-24 f-b189: verifier b189 (log 23586): Implementations line from Anthropic's auto-mode study moved here from judge-review-surface-by-reviewer-accuracy, since planting one known dangerous prompt and scoring the catch is this idea's method; statement unchanged
- 2026-11-27 p: owner accepted proposal planted-ground-truth@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/5 (sources/owner/2026-11-27-walkthrough-evaluation-5-reference-and-run-integrity.md; review/evaluation-5-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
