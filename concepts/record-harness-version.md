---
name: Record the harness version with every result
aliases: [harness drift, pin the scaffold version]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a result belongs to one model plus harness; differs: that idea is about who picks a change"}
  - {to: ablation-ladder, type: supports, why: "an unrecorded harness change is an ingredient that moved between rungs"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: harness and model interact; differs: this treats harness drift as a confound in any comparison, not as aids to retire"}
---
A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model version with every result, and compare results only within one version.

## Implementations
- notes/items/arxiv-org-abs-2607-03691.md: 35 releases of one coding-agent harness, model fixed and self-hosted
- notes/items/arxiv-org-abs-2610-38610.md: each repair score names its executor (model id, harness version, decoding settings); scores go stale when a pinned name's model changes (unmeasured)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: reasoning effort changes cost 2-4x and outcome direction by model, so pin it beside the model; any change is a new baseline (unmeasured)
- notes/items/arxiv-org-abs-2410-03492.md: record provider route, exact model string, sampling settings, date and repeat count per run; freeze sampling per series (unmeasured)
- notes/items/arxiv-org-abs-2608-13867.md: many "model" failures come from harness, retrieval, state or verifier; pins model, decoding, prompts, task revision, tools, harness and evaluator, three repeats minimum (unmeasured)
- notes/items/arxiv-org-abs-2610-22791.md: a harness fallback that submits the sandbox git diff fixes agent mistakes and inflates its score (note's judgment; the case to avoid)
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench runs every model in one minimal scaffold with fixed settings, so scores compare models (unmeasured)
- notes/items/arxiv-org-abs-2608-03392.md: deeper changes harder to attribute and reverse
- +16 more like these: notes/items/gh-jameskomo-config-drift-checker.md; notes/items/arxiv-org-abs-2610-34491.md (effort pinned per run); notes/items/arxiv-org-abs-2610-37332.md (release is setup); notes/items/gh-human-agent-society-reef.md (rollback-able releases); notes/items/gh-metr-inspect-agents.md; notes/items/gh-openai-symphony.md; notes/items/gh-proteus-evolve-proteus.md; notes/items/gh-trailofbits-claude-code-devcontainer.md (agent CLI unpinned); notes/items/gh-ukgovernmentbeis-inspect-ai.md (commit, packages, limits); notes/items/nullprogram-com-blog-2026-10-31.md (count silent harness repairs); notes/items/arxiv-org-abs-2404-09952.md (frozen grading set); notes/items/thinkingmachines-ai-blog-defeating-nondeterminism-in-llm-inference.md (snapshot id and request time); notes/items/gregoryszorc-com-blog-2021-04-06-surprisingly-slow.md (power state beside timings, unmeasured); notes/items/docs-claude-com-en-docs-claude-code-memory.md (loaded bytes, unmeasured); notes/items/gh-letta-ai-letta.md; notes/items/arxiv-org-abs-2506-02954.md (MutGen's shipped run script has the mutation-report injection commented out, so it does not reproduce the headline condition (the case to avoid))
- notes/items/arxiv-org-abs-2607-02436.md: the study separates model, reasoning effort, tool and prompt, which model-level leaderboards mix; effort is held as its own recorded setting
- notes/items/gh-caoshiyi-eat.md: EAT commits every iteration with its score in the message, so each result is tied to the code that produced it (unmeasured)
- notes/items/arxiv-org-abs-2608-26218.md: holds weights, tasks, window, tools and evaluator fixed and changes one checked-in harness package; "model X scores Y" is underspecified, since the solver is model plus harness
- notes/items/arxiv-org-abs-2605-15184.md: how context is delivered, inline or as a file the agent must open, is its own variable apart from content, so a result holds only for the harness and delivery path recorded with it
- notes/items/gh-humanlayer-12-factor-agents.md: frameworks got teams to 70-80% quality and blocked the rest until they owned the prompts, context and loop themselves (position paper, unmeasured)
- notes/items/arxiv-org-abs-2610-35767.md: the note infers that every harness cap (steps, output tokens, timeouts) must be checked against real-run failures, not set by guess, since caps dropped answers outright (inferred)

## History
- 2026-11-16 b10: created from the harness-evolution study; no idea covered harness drift as a confound
- 2026-11-16 b11: refined with Repairs for Whom; overlaps relation to select-changes-with-the-deployed-agent; statement unchanged
- 2026-11-16 b11: refined with runner-images issue 14326; statement unchanged
- 2026-11-16 f-b11: runner-images issue 14326 line removed (verifier b11: antivirus state on a machine is not the agent harness or model); statement unchanged
- 2026-11-16 b13: pin-the-verifier (technique) attached; statement unchanged
- 2026-11-16 b14: refined with the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: frame-attribute-copied (evidence+) attached from Pydantic AI; statement unchanged
- 2026-11-16 b15: refined with Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b15: refined with Parsimony; statement unchanged
- 2026-11-16 b15: log-compaction-per-run (technique) attached from OpenAI's compaction-summary misalignment reports; statement unchanged
- 2026-11-16 b16: refined with the benchmark-nondeterminism study; provider-and-settings-move-the-mean (evidence+) attached; statement unchanged
- 2026-11-16 b16: refined with SWE-rebench; statement unchanged
- 2026-11-16 f-b15: Ronacher's The Coming Loop line removed (verifier b15: a wish for legible loop changes says nothing about recording versions); Parsimony line removed and split to pin-metric-tool-version and preregister-runs-keep-failures (verifier b15: the analyzer is the scoring tool, not the harness); statement unchanged
- 2026-11-16 b17: bound from Terminal-Bench 2.0; statement unchanged
- 2026-11-16 b18: refined with Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b18: probe-served-model-backend and same-sandbox-for-every-harness (technique) attached from Harness or Model?; statement unchanged
- 2026-11-16 b18: harness-losses-from-caps, preamble-times-steps-sets-bill and harness-parts-moved-cost-not-passes (evidence+) attached from What Does a Harness Buy?; statement unchanged
- 2026-11-16 b18: bind-frozen-harness-to-hashes (technique) attached from System1-Arena; statement unchanged
- 2026-11-16 b18: refined with Self-HPO; statement unchanged
- 2026-11-16 f-b17: Terminal-Bench 2.0 bound line removed (verifier b17: an unmeasured claim that the model matters more than the scaffold is not a case where recording the harness version fails); statement unchanged
- 2026-11-16 b19: refined with the reasoning-effort economics paper; statement unchanged
- 2026-11-16 b19: refined with the instruction-stack census (counted line; tail glosses shortened for room, content kept); harness-input-dwarfs-prompt, instruction-stacks-change-between-releases and capture-first-model-request attached; statement unchanged
- 2026-11-16 b20: one-gate-zeroed-the-harness (evidence+) and transfer-snapshot-fresh-baseline (technique) attached from the continual harness-evolution paper; statement unchanged
- 2026-11-16 b20: waste-varies-by-task-and-harness (evidence+) attached from the token-waste paper; statement unchanged
- 2026-11-16 b20: Sources line on log-compaction-per-run from How Compaction Works in Pi; statement unchanged
- 2026-11-16 f-b19: harness-text-in-user-role (evidence+) attached, moved from content-keeps-its-trust-tier (verifier b19): an observed hidden input beside the census findings; statement unchanged
- 2026-11-16 b21: refined with Reef (counted line); score-cache-keyed-by-context (technique) attached; statement unchanged
- 2026-11-16 b22: pin-result-to-item-version (technique) attached from Langfuse; statement unchanged
- 2026-11-16 b22: self-edited-scaffold-reported-gain (evidence+) attached from SICA; statement unchanged
- 2026-11-16 b22: prompts-immutable-by-name (technique) attached and refined (counted line) from METR inspect-agents; statement unchanged
- 2026-11-16 b22: context-imports-silently-dropped (evidence+) attached from a personal chat-agent repo; statement unchanged
- 2026-11-16 b22: refined with Symphony (counted line); statement unchanged
- 2026-11-16 b23: environment-reference-hash (technique) attached from SPACE; statement unchanged
- 2026-11-16 b23: selection-view-eligibility (technique) attached from Proteus; statement unchanged
- 2026-11-16 b23: refined with Proteus (counted line); Reef gloss shortened for room; statement unchanged
- 2026-11-16 b23: load-proof-by-hash (technique) attached from RSI-Flow; statement unchanged
- 2026-11-16 b23: writable-roots-in-candidate-identity (technique) attached from Gear; statement unchanged
- 2026-11-16 b23: noise-rises-with-concurrency (evidence+) attached from cap-evolve; statement unchanged
- 2026-11-16 b24: refined with Trail of Bits' devcontainer (counted line); two glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b24: refined with Inspect AI (counted line); 2410-03492 gloss shortened for room, content kept; statement unchanged
- 2026-11-16 b24: harness-moved-one-model-7-points (evidence+) attached from SWEeper-Bench; statement unchanged
- 2026-11-16 b24: refined with Prospero (counted line); 2607-03691 gloss shortened for room; statement unchanged
- 2026-11-16 b25: exact-model-input-per-step (technique) attached from SWE-agent trajectories; statement unchanged
- 2026-11-16 b25: refined with Thinking Machines' nondeterminism post (counted line; one gloss shortened for room); statement unchanged
- 2026-11-16 b25: refined with LLMorpheus (counted line; three glosses shortened for room); record-and-replay-model-calls (technique) attached; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 11 lines counted; glosses shortened, no source dropped
- 2026-11-16 b27: harness-moved-pass-rate-8-points (evidence+) attached from SessionFarmer; statement unchanged
- 2026-11-16 b30: skill-effect-flips-across-harnesses (evidence+) attached from SWE-Skills-Bench; statement unchanged
- 2026-11-16 b30: refined with the self-evolving coding agents survey (counted line); two glosses shortened for room; statement unchanged
- 2026-11-16 b30: effort-changes-model-habit (evidence+) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 f-b24: verifier b24 (log 2999): 'outside the agent' restored to the 2610-22791 gloss and 'in the run record' to the HumanLayer gloss, cut by the b24 trim; two other glosses reworded for room, content kept; statement unchanged
- 2026-11-16 f-b24: refined with Szorc's Surprisingly Slow (counted line; verifier b24 missed item at log 3045); three glosses reworded for room, content kept; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with the Claude Code memory docs (counted line); statement unchanged
- 2026-11-16 b31: log-rendered-start-context (technique) attached from Gas Town; statement unchanged
- 2026-11-16 b31: refined with the Letta repo (counted line: results named after a retired system measure the old server; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b32: harness-moved-cost-more-than-success, non-native-harness-often-best and post-hoc-turn-cap-changed-success (evidence+) attached from HarnessTax; statement unchanged
- 2026-11-16 f-b29: grader-port-changed-the-bar detached and moved to check-the-scoring-instrument (verifier b29, log 3734); statement unchanged
- 2026-11-16 b37: refined with config-drift-checker (counted line); statement unchanged
- 2026-11-16 b38: evidence or technique attached from mu (see b38 log); statement unchanged
- 2026-11-16 f-b31: gregoryszorc counted-entry gloss gets back 'beside timings' (verifier b31, log 4153: the b31 refine cut what the instance records the power state beside); SWE-rebench and 2610-22791 lines reworded shorter, content kept; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: model-swaps-moved-review-f1-little (evidence+) attached from the Kodus recall post; statement unchanged
- 2026-11-16 f-fix-b35: SWE-rebench line reads 'one minimal scaffold with fixed settings' again (verifier fix-b35, log 5314); statement unchanged
- 2026-11-16 f-fix-b35: 2608-03392 counted entry written out as a full line with its gloss unchanged, so the counted line sits past the first 8; count +16 to +15
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 f-m-b39: count line header restored to "+15 more like these" (verifier m-b39, log 6139): no lane b39-b42 added to it, so nothing was merged; statement unchanged
- 2026-11-16 b50: refined with MutGen (counted line); statement unchanged
- 2026-11-16 b51: refined with the reasoning-effort study; higher-effort-raised-first-try-perfect (evidence+) attached; statement unchanged
- 2026-11-16 b52: evidence attached from the cost-inefficient behaviours paper; statement unchanged
- 2026-11-16 b52: evidence attached from LibraryDesignBench; statement unchanged
- 2026-11-16 b52: evidence attached from AgentSWE; statement unchanged
- 2026-11-16 b53: refined with EAT; statement unchanged
- 2026-11-16 b54: refined with Same Model, Different Harness; harness-package-gain-tight-windows (evidence+) attached; statement unchanged
- 2026-11-16 b58: refined with the grep-vs-vector harness paper; three findings attached; statement unchanged
- 2026-11-16 b60: refined with 12-Factor Agents; statement unchanged
- 2026-11-16 b61: refined with arXiv 2610.35767; statement unchanged
