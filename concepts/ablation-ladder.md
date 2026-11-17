---
name: Add one ingredient at a time to see what each does
aliases: [ablation ladder]
kind: process
parent: null
io: {input: a system with several ingredients, operation: "score baseline, then each added piece in turn (instructions only, raw history, curated memory)", output: the effect of each piece}
hubs:
  - {hub: unattributed-results, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: both split one result into causes}
  - {to: cost-beside-accuracy, type: overlaps, why: "shared: extra compute can pass for a feature's gain; differs: that idea keeps cost as a reported axis of every comparison"}
---
Score a system as a ladder: baseline, then each ingredient added separately. Part of a reported gain often comes from a better prompt or extra compute, not the feature named.

## Implementations
- notes/items/arxiv-org-abs-2504-07952.md: Dynamic Cheatsheet compares BL, DC-empty, full history and curated memory
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion ablation separates tests alone, reflection alone and both
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench zero-shot control (under 4% without history vs 48.6% with) and a compute-matched comparison
- notes/items/arxiv-org-abs-2508-00031.md: GCC adds one component per rung; more tool calls than baselines, an uncontrolled confound
- notes/items/arxiv-org-abs-2605-12978.md: memory collapse: a raw-rollout rung per distillation method; it often won
- bound: notes/items/arxiv-org-abs-2608-08311.md: Ouroboros never compares an evolved harness with its starting harness under the same model, so self-evolution's share of its scores is unknown (the case to avoid)
- +23 more like these: notes/items/arxiv-org-abs-2502-02533.md (topology over tuned prompts); notes/items/arxiv-org-abs-2506-13131.md (AlphaEvolve ablations, magnitudes unchecked); notes/items/arxiv-org-abs-2604-25850.md (one-tool seed, unmeasured); notes/items/neurips-cc-virtual-2026-172912.md (guard value shows on removal, inferred); notes/items/arxiv-org-abs-2606-29914.md (MemDelta: one factor per comparison); notes/items/arxiv-org-abs-2603-28052.md (one change per harness, unmeasured); notes/items/gh-earendil-works-pi.md (minimal agent dir for the absent arm, avoid); notes/items/gh-agentskills-agentskills.md (with and without the skill, unmeasured); notes/items/gh-championswimmer-pi-subagent-manager.md (harness picks when helper output shows); notes/items/arxiv-org-abs-2602-11988.md (no, generated and developer file arms); notes/items/gh-rtk-ai-rtk.md (output-changing tool out of graded runs, unmeasured); notes/items/arxiv-org-abs-2610-29303.md (Thm 3.3: unvaried factors unattributable); notes/items/arxiv-org-abs-2610-31972.md (joint edits, avoid); notes/items/arxiv-org-abs-2610-37332.md (shipped rule repeated); notes/items/arxiv-org-abs-2611-01135.md (vs base, same day); notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md (minimal seed, unmeasured); notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md (simpler loops held); notes/items/gh-proteus-evolve-proteus.md; notes/items/arxiv-org-abs-2607-27250.md (channel and content changed together, avoid); notes/items/gh-anthropics-skills.md; notes/items/arxiv-org-abs-2603-29919.md; notes/items/gh-devmortimer-pi-warden.md (uncontrolled headline; avoid); notes/items/arxiv-org-abs-2304-05128.md
- notes/items/gh-microsoft-tokeneconomizer.md: TokenEconomizer runs each mechanism as its own arm (inject-only, untool-only, spiral-only), paired by task instance against the baseline (unmeasured)
- notes/items/surgehq-ai-blog-benchmarking-coding-agent-harnesses.md: a higher-effort arm of the same agent is the cheap rung a harness or context change must beat, with cost recorded, ideally at equal dollars (note's recommendation, unmeasured)
- +22 more like these: notes/items/arxiv-org-abs-2502-02533.md (topology over tuned prompts); notes/items/arxiv-org-abs-2506-13131.md (AlphaEvolve ablations, magnitudes unchecked); notes/items/arxiv-org-abs-2604-25850.md (one-tool seed, unmeasured); notes/items/neurips-cc-virtual-2026-172912.md (guard value shows on removal, inferred); notes/items/arxiv-org-abs-2606-29914.md (MemDelta: one factor per comparison); notes/items/arxiv-org-abs-2603-28052.md (one change per harness, unmeasured); notes/items/gh-earendil-works-pi.md (minimal agent dir for the absent arm, avoid); notes/items/gh-agentskills-agentskills.md (with and without the skill, unmeasured); notes/items/gh-championswimmer-pi-subagent-manager.md (harness picks when helper output shows); notes/items/arxiv-org-abs-2602-11988.md (no, generated and developer file arms); notes/items/gh-rtk-ai-rtk.md (output-changing tool out of graded runs, unmeasured); notes/items/arxiv-org-abs-2610-29303.md (Thm 3.3: unvaried factors unattributable); notes/items/arxiv-org-abs-2610-31972.md (joint edits, avoid); notes/items/arxiv-org-abs-2610-37332.md (shipped rule repeated); notes/items/arxiv-org-abs-2611-01135.md (vs base, same day); notes/items/gh-china-qijizhifeng-agentic-harness-engineering.md (minimal seed, unmeasured); notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md (simpler loops held); notes/items/gh-proteus-evolve-proteus.md; notes/items/arxiv-org-abs-2607-27250.md (channel and content changed together, avoid); notes/items/gh-anthropics-skills.md; notes/items/arxiv-org-abs-2603-29919.md; notes/items/gh-devmortimer-pi-warden.md (uncontrolled headline; avoid)
- notes/items/gh-wanshuiyin-auto-claude-code-research-in-sleep.md: its one number is a single uncontrolled 8-hour run credited to cross-family review; same-family and cross-family review were never compared (the case to avoid)
- notes/items/gh-fallow-rs-fallow.md: a tool's agent install writes instruction files, skills, a tool server and hooks; inside a controlled run that is uncontrolled context that would contaminate an arm comparison (unmeasured)
- notes/items/kiro-dev-docs-specs-concepts.md: when comparing two formats of the same input, both must hold the same facts, or any gain comes from the facts rather than the format (the note's judgment, unmeasured)

## History
- 2026-11-15 b1: created from Dynamic Cheatsheet; Reflexion's ablation added as a second instance
- 2026-11-15 b1: refined with MemoryAgentBench; statement unchanged, adds compute-matched arms as a rung
- 2026-11-15 b2: refined with GCC; statement now names extra compute (tool calls) as a second confound beside prompt changes
- 2026-11-15 b2: memory collapse adds raw input as a required rung; PERMA children placed
- 2026-11-15 s1: name widened from "what helps" to "what each does"; distractor-probe and measure-forward-transfer placed as children; project content moved to consumption layer
- 2026-11-15 b3: oracle-arm placed as child (VitaBench 2.0)
- 2026-11-15 b3: entry-propagation-recovery placed as child (Compliance Trap)
- 2026-11-15 b3: refined with Ouroboros; a missing baseline rung
- 2026-11-16 s2: hub review v2 applied (signed off): hub unattributed-results
- 2026-11-16 b5: refined with the AGENTS.md evaluation; statement unchanged; an absent-file rung for a context element
- 2026-11-16 b6: refined with Meta-Harness; statement unchanged
- 2026-11-16 f7: also under self-improvement-stalls: a reported gain may come from a prompt or compute, not the search
- 2026-11-16 b7: one-change-per-variant attached (TestPrism); statement unchanged
- 2026-11-16 b7: refined with pi; statement unchanged; absent-everything-control attached; Meta-Harness line folded into the count
- 2026-11-16 b7: interleave-arms-in-one-batch attached (textbook-baselines preprint); statement unchanged
- 2026-11-16 b9: feature-switches-with-explain (technique) and joint-cuts-missed-by-single-ablation (evidence-) attached from g-harness-evals; statement unchanged
- 2026-11-16 b9: overlaps relation to cost-beside-accuracy added; simple-loops-match-complex-agents (evidence+) attached from AI Agents That Matter; statement unchanged
- 2026-11-16 b10: evidence attached from the reasoning-cost study; statement unchanged
- 2026-11-16 b10: Agent Skills spec: implementation or technique added; statement unchanged
- 2026-11-16 b11: refined with MemDelta (one factor per comparison); random-retrieval-arm attached; statement unchanged
- 2026-11-16 b12: rule-and-inverse-grid (technique) attached; statement unchanged
- 2026-11-16 b12: refined with the persistent constraint compliance audit; statement unchanged
- 2026-11-16 b13: count-net-not-apparent-gain (technique) attached; statement unchanged
- 2026-11-16 b13: vary-only-the-topology (technique) attached; statement unchanged
- 2026-11-16 b13: reverse-apply-agent-tests (technique) attached; statement unchanged
- 2026-11-16 b14: refined with pi-subagent-manager (counted line); statement unchanged
- 2026-11-16 b14: refined with rtk (counted line); AGENTS.md-study line folded into the count for room, content kept; statement unchanged
- 2026-11-16 b14: pi-subagent-manager tail entry shortened for room, content kept; statement unchanged
- 2026-11-16 b15: content-free-turn-control (technique) attached from the SWE-agent review_on_submit_m study; statement unchanged
- 2026-11-16 b17: refined with Agentic Harness Engineering (counted line); statement unchanged
- 2026-11-16 f-b16: refined with AlphaEvolve's per-ingredient ablations (counted line), moved from evolve-ablations-each-hurt (verifier b16: none of the ablations removes the archive, so they test ingredients, not archive over greedy); statement unchanged
- 2026-11-16 f-b16: three counted tail entries and the memory-collapse line shortened for room, content kept; statement unchanged
- 2026-11-16 b18: shuffle-arms-from-fresh-state (technique) attached from Token Reduction Is Not Cost Reduction; statement unchanged
- 2026-11-16 b18: raw-trace-arm-beside-distilled (technique) attached from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b19: refined with ExpEvolve (counted line); three tail glosses shortened for room, content kept; statement unchanged
- 2026-11-16 b19: refined with the reproducible offline eval paper (counted line); statement unchanged
- 2026-11-16 b19: refined with the instruction-stack census (counted line; tail glosses shortened for room, content kept); statement unchanged
- 2026-11-16 b19: refined with the prompt-search null-result paper (counted line; tail glosses shortened for room); prompt-search-null-on-strong-reasoners (evidence+) attached; statement unchanged
- 2026-11-16 b20: answer-prompt-beat-memory-system (evidence+) attached from the LoCoMo audit post; statement unchanged
- 2026-11-16 b20: Sources line on content-free-turn-control from ECC; statement unchanged
- 2026-11-16 b20: request-capture-exposure-check (technique) attached from UNCUT; statement unchanged
- 2026-11-16 b21: refined with the AHE repo (counted line); statement unchanged
- 2026-11-16 b21: refined with DSH harness evolution (counted line); statement unchanged
- 2026-11-16 b21: exposure-proof-before-adoption (technique) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b21: gain-was-answer-form (evidence+) and count-form-failures-apart (technique) attached from Hermit; statement unchanged
- 2026-11-16 b23: remove-the-perturbation-probe (technique) attached from Proteus; statement unchanged
- 2026-11-16 b23: refined with Proteus (counted line); statement unchanged
- 2026-11-16 b29: refined with MASS (counted line; two glosses shortened for room); statement unchanged; prompts-gave-most-multi-agent-gain attached; also context-gain-task-prompt-drifted (Promptbreeder), workflow-operators-added-little (AFlow), one-test-pair-coverage-control (Just et al.)
- 2026-11-16 b30: flip-only-the-skill (technique) attached from SWE-Skills-Bench; statement unchanged
- 2026-11-16 b30: invoke-skip-branch-pairs (technique) attached from Skill or Skip; statement unchanged
- 2026-11-16 b30: seed-context-pilot (evidence+) attached from Agent Retrieval Bench; statement unchanged
- 2026-11-16 b30: refined with the two-agent context-file ablation (counted line; GCC and DSH glosses shortened for room); statement unchanged
- 2026-11-16 b30: matched-frozen-agent-baseline (technique) attached from the self-evolving coding agents survey; statement unchanged
- 2026-11-16 b30: render-variants-from-one-source (technique) attached from Skill Blocks; statement unchanged
- 2026-11-16 b30: context-techniques-subadditive (evidence+) attached from Same Context, Different Agents; statement unchanged
- 2026-11-16 b30: controller-parts-each-cut-cost (evidence+) attached from TokenEconomizer; statement unchanged
- 2026-11-16 b30: section-built-skills (technique) attached from LangChain's Evaluating Skills; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with anthropics/skills (counted line; one older gloss shortened for room, wording only); statement unchanged
- 2026-11-16 b32: refined with SkillReducer (counted line); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b36: refined with pi-warden (counted line); one older gloss shortened for room, wording only; statement unchanged
- 2026-11-16 b38: evidence or technique attached from mu (see b38 log); statement unchanged
- 2026-11-16 f-b31: AlphaEvolve counted-entry gloss gets back 'magnitudes unchecked' (verifier b31, log 4076: the b31 refine cut another source's caveat for room); statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b39: culprit-priors-cut-cost-not-error (evidence+) attached from the flake-aware culprit finding paper; statement unchanged
- 2026-11-16 b39: preloaded-graph-left-tool-unused (evidence+) attached from the Kodus recall post; statement unchanged
- 2026-11-16 b40: refined with Osmani's agent-file audit post (counted line, bare path for room: score each context component on the failure it claims to prevent, and log process measures, inferred); statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: b40 lane count line folded into the existing count line (+22 to +23); statement unchanged
- 2026-11-16 b43: evidence attached from When Do Summaries Become Instructions?; statement unchanged
- 2026-11-16 b43: eval-every-chain-one-change-per-run attached from the fold-subagents post; statement unchanged
- 2026-11-16 b44: drop-warm-up-window and randomise-by-interacting-clusters (technique) attached from the NudgeBot paper; statement unchanged
- 2026-11-16 f-b40: entry from addyosmani-com-blog-audit-your-agent-files removed (verifier b40, log 5858): per-gene scoring is the note's plan for a project, not in the post; statement unchanged
- 2026-11-16 f-b40: memory-papers-skip-raw-baseline (evidence+) attached from the Memory Tax paper (verifier b40, missed item); statement unchanged
- 2026-11-16 b49: Implementations line from Self-Debugging; statement unchanged
- 2026-11-16 b51: router-gain-came-from-handoff (evidence+) attached from Scrouting; statement unchanged
- 2026-11-16 b52: evidence attached from TDD-Agent; statement unchanged
- 2026-11-16 b52: vary-placement-at-fixed-count (technique) attached; statement unchanged
- 2026-11-16 b52: evidence attached from the failure-memory study; statement unchanged
- 2026-11-16 b53: refined with the TokenEconomizer repo; statement unchanged
- 2026-11-16 b54: per-step-nudge-carried-tool-gain (evidence+) attached from Live-SWE-agent; statement unchanged
- 2026-11-16 b54: refined with Surge AI's harness benchmark; statement unchanged
- 2026-11-16 b54: ledger-ablation-either-half (evidence+) attached from Ledger; statement unchanged
- 2026-11-16 f-b47: refined with auto-claude-code-research-in-sleep (verifier b47, log 7043: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-b49: Self-Debugging count entry moved to the consumption layer, +23 to +22 (verifier b49, log 7293); statement unchanged
- 2026-11-16 b57: refined with fallow; statement unchanged
- 2026-11-16 b57: refined with Kiro specs docs; statement unchanged
