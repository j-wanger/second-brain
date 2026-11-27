---
name: Locate the part behind a failure before editing it
aliases: [edit-site localization, action spectrum, fault localization for skills]
kind: process
parent: verbal-reflection-on-failure
theme: improving-the-harness
io: {"input": "a failure, the skill or prompt, and where available passing and failing runs", "operation": "locate the part behind the failure by suitable means, such as run contrasts, inspection or a tested hypothesis, keeping uncertain sites labelled", "output": "a labelled edit site and the smallest coherent change"}
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: small-shards-localize-failures, type: borrows_from, why: "both narrow diagnosis toward the part behind a failure without establishing its cause; that one splits the change, this one uses run contrasts or other diagnosis"}
  - {to: refine-callees-before-callers, type: overlaps, why: "shared: an edit that fixes one target can break another; differs: there the cure is locating the edit site, here ordering edits across dependent parts"}
---
Before editing a skill or prompt, locate the part behind a failure where feasible; contrasting failing and passing runs is one aid. Prefer the smallest coherent edit, broader when justified, since whole-run rewrites can fix one task and break others.

## Implementations
- notes/items/arxiv-org-abs-2610-11858.md: SkillMorph scores normalized actions by Ochiai over three runs per task, maps the top 10 to skill line ranges, and merges one proposal per site; same model runs agent and evolution, no public code
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: FAMAS applies spectrum-based fault localization across many runs, ranking suspects by how often they appear in failing versus passing runs (survey summary)
- notes/items/gh-cryer-agent-eval.md: on a flipped case, agent-eval diffs the baseline and candidate tool-call sequences and outputs; it uses only the first sample, which may not be the run that failed (unmeasured)
- notes/items/gh-langchain-ai-langmem.md: LangMem's multi-prompt optimizer asks a model classifier which named prompts contributed to degraded performance and rewrites only those (unmeasured)
- sources/repos/OpenHands__extensions.md: production signal events go to a model with the skill's own prompt files, which returns issues, frequencies, trace links and exact prompt diffs; no contrast with passing runs (unmeasured)
- sources/repos/THU-Agent__continual-harness-evolution.md: the evolver prompt calls partial-pass tasks the most valuable: compare passing and failing rollouts of the same task at the divergence point and make the winning strategy the default (unmeasured)
- sources/repos/eunomia-bpf__agentsight.md: a failure is patched in the skill that owned the failed decision, not the downstream one where it surfaced, so later-stage skills do not pile up guards for upstream failures (unmeasured)

## History
- 2026-11-16 b27: created from SkillMorph as a child of reflect-only-on-fixable-failures; it adds where in the edited part to change, found by contrast with passing runs
- 2026-11-16 b55: overlaps relation added to split-proposal-from-credit (new, MIPRO)
- 2026-11-16 b56: refined with GSE; statement unchanged
- 2026-11-16 b56: overlaps relation to refine-callees-before-callers added (SpecForge); statement unchanged
- 2026-11-16 f-b55: overlaps relation to split-proposal-from-credit removed (verifier b55, log 8376): that idea is dropped; statement unchanged
- 2026-11-16 f-b56: GSE line removed (verifier b56, log 8535): GSE argues against local per-trace patches, the opposite of editing only there; moved to propagate-invalidation; statement unchanged
- 2026-11-16 b66: refined with the trajectory-analysis survey; statement unchanged
- 2026-11-16 b68: refined with agent-eval; statement unchanged
- 2026-11-17 b71: refined with LangMem; statement unchanged
- 2026-11-17 b101: refined with the OpenHands trace-analysis tool; statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b124: refined with the AgentSight repo study; statement unchanged
- 2026-11-18 b141: single-sample-reflection-worst-cell (evidence+) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 f-b140: verifier b140 (log 19168): Implementations line from the AutoSaddler repo study, moved from the parent reflect-only-on-fixable-failures; statement unchanged
- 2026-11-18 f-b140: AutoSaddler line moved back to reflect-only-on-fixable-failures: as the 8th counted line it puts the body at 277 words (cap 250) even at its shortest, and other sources' lines may not be cut; statement unchanged
- 2026-11-18 c: fix-where-replicates-diverge demoted to technique fix-where-replicates-diverge, attached here ('where they diverge ... that point is what to fix' is one specific way to carry out 'locate the part of the skill or prompt behind a failure ... and edit only there', using replicate divergence instead of pass/fail contrast; one source.)
- 2026-11-27 improving-the-harness closeout: io revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-metadata-2026-11-27.json); relation why (to small-shards-localize-failures) revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal localize-the-edit-site@improving-the-harness-walkthrough-2026-11-27; statement replaced
