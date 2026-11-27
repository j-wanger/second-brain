---
name: "The mutation step can read evidence from the wider population"
aliases: [population-wide evidence, group distillation, population block]
kind: pattern
parent: search-from-an-archive
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: evolve-the-mutation-instructions, type: overlaps, why: "shared: both change the proposal step, not parent selection; differs: here the proposer reads more outcomes, there the instruction that makes proposals is itself mutated and selected"}
  - {to: derive-from-raw-not-prior-summaries, type: contrasts, why: "here computed outcome counts plus a short observation drove the change; raw failure trajectories from other agents alone did not"}
---
Applied to the proposal step: the proposer can read outcomes from other evaluated variants, including those never eligible as parents, not only the chosen parent, selected or summarized as the next proposal needs. Parent selection stays as it was.

## Implementations
- notes/items/arxiv-org-abs-2610-36660.md: PCE separates the population (every evaluated child) from the archive (possible parents); with three or more members' records on a task, a distill step writes a population block the parent's diagnosis treats as a hypothesis
- notes/items/gh-microsoft-skillopt.md: the optimizer gets a buffer of past steps: failure patterns with task IDs and, for rejected steps, the exact edits tried and the score drop (unmeasured)
- notes/items/arxiv-org-abs-2608-07645.md: Mendel Godel Machine diagnoses from comparisons, the same agent across tasks and other agents on the same task, instead of one failed task; selection is inherited unchanged
- notes/items/arxiv-org-abs-2608-07645.md: feed the reflection step paired success and failure transcripts from discordant cells already computed for selection; keep it only if more proposals survive selection (unmeasured)
- notes/items/gh-cmpnd-ai-skilled-proposer.md: a journal of each proposal with parent, new text, change summary and word delta; the newest 12 entries go into every later proposal prompt (unmeasured)
- notes/items/gh-stanford-iris-lab-meta-harness.md: the proposer reads a per-candidate ledger (hypothesis, changes, per-task scores, delta) to avoid repeats (unmeasured)
- +4 more like these: notes/items/gh-sakanaai-shinkaevolve.md (archive samples and top-k as inspirations, unmeasured); notes/items/letta-com-blog-skill-learning.md (every prior candidate's report and eval output, unmeasured); notes/items/gh-letta-ai-letta-code.md (N candidates read prior attempts' reports from disk, unmeasured); notes/items/arxiv-org-abs-2408-08435.md (whole archive in the prompt, unmeasured)
- notes/items/gh-anative-lab-evoagentx.md: EvoAgentX keeps the full search history, rejected candidates included, each with its parent and how it was made; the note proposes letting mutation read those failures (unmeasured)
- sources/repos/ShengranHu__ADAS.md: every generation pastes the whole scored archive into the meta agent's prompt, then two reflection turns check the design's novelty against the archive and its implementation mistakes (unmeasured)
- sources/repos/Tencent__SkillHone.md: each rejected candidate gets a record with its scores, a validation regression returns as a failure category, and the next prompt asks for a different focused improvement; a patience counter stops stalled loops (unmeasured)
- sources/repos/cmpnd-ai__skilled-proposer.md: the proposal journal marks each entry accepted when later chosen as a parent; every 5 closed entries distilled lessons lead later proposal prompts (unmeasured)
- bound: sources/repos/sentient-agi__EvoSkill.md: the abstract Feedback Descent loop resets feedback history when a candidate wins, holding that failures against an old baseline may no longer apply; the agent loop keeps appending (unmeasured)

## History
- 2026-11-16 b19: created from PCE as a child of search-from-an-archive; it adds what the proposer reads, not how parents are drawn
- 2026-11-16 b21: edit-ledger-for-proposer (technique) attached from RRSI; statement unchanged
- 2026-11-16 b22: refined with SkillOpt; statement unchanged
- 2026-11-16 b23: proposer-sees-last-rejection (technique) attached from RSI-Flow; statement unchanged
- 2026-11-16 b23: refined with the ShinkaEvolve repo; statement unchanged
- 2026-11-16 b26: refined with the Mendel Godel Machine; statement unchanged; comparative-diagnosis-beat-single-failure (evidence+) and two techniques attached
- 2026-11-16 b27: refined with skilled-proposer; statement unchanged
- 2026-11-16 b29: overlaps relation to evolve-the-mutation-instructions; lineage-of-elites-to-mutator (technique) and mutator-ignored-fitness-numbers (evidence-) attached from Promptbreeder; statement unchanged
- 2026-11-16 b31: refined with Letta Code; statement unchanged
- 2026-11-16 b32: refined with the Meta-Harness repo; proposer-read-82-files (evidence+) attached; statement unchanged
- 2026-11-16 b32: refined with Letta's learning harness; statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b41: refined with ADAS; record-why-each-variant-was-tried (technique) attached; statement unchanged
- 2026-11-16 m-b39: restored 1 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: b41 lane count line folded into the existing count line (+3 to +4); statement unchanged
- 2026-11-16 b67: refined with EvoAgentX; statement unchanged
- 2026-11-17 b95: proposer-sees-each-candidates-worst-runs (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b105: refined with the ADAS repo study; statement unchanged
- 2026-11-17 b106: refined with the SkillHone repo study; statement unchanged
- 2026-11-17 b119: refined with the skilled-proposer repo study; statement unchanged
- 2026-11-17 b127: proposer-inputs-as-files-with-history (technique) attached from the GEPA repo study; statement unchanged
- 2026-11-18 b155: bound line from the EvoSkill repo study; statement unchanged
- 2026-11-18 b156: proposer-sees-best-traces-and-task-impact (technique) attached from the cap-evolve repo study; statement unchanged
- 2026-11-27 p: owner accepted proposal mutation-reads-the-population@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
