---
name: "Keep enough rationale for instruction lines, for their maintainers"
aliases: [instruction files only grow, maintainer comments]
kind: principle
parent: note-is-a-bet
theme: context-engineering
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
  - {hub: context-budget, role: also}
relations:
  - {to: exceptions-retire-by-check, type: overlaps, why: "shared: each keeps enough rationale and applicable reconsideration conditions to decide whether an entry still serves its purpose; differs: that one is a verified exit condition, this one the reason behind an instruction, with no per-line rule"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: keep enough rationale to decide whether an aid or instruction still serves its purpose; differs: this one keeps rationale available to maintainers, its visibility to the agent chosen for its useful role (one source tested hidden comments), and explains why instruction files grow"}
---
Applied to instruction files: they tend to grow, since a reason is cheap to note when added and costly to rebuild. Keep enough rationale where maintainers can see it, such as the need and evidence; no per-line note is required.

## Implementations
- notes/items/arxiv-org-abs-2608-11095.md: field study of agent instruction files in 1,867 repos, then a controlled test of per-instruction comments a maintainer model reads and code strips before the executor sees the prompt
- notes/items/arxiv-org-abs-2610-31715.md: cites the argument that rules without a reason become too risky to delete, so files grow (cited abstract only)
- sources/repos/agentsmd__agents.md.md: the site's own agent file bans the production build in the agent session and states why: it disables hot reload and can leave the dev server inconsistent; the reason sits in the agent's own file, in its view rather than hidden from it (contrary placement, unmeasured)
- sources/repos/eunomia-bpf__agentsight.md: mature skills apply one-in-one-out, so a patch adding a rule generalizes an existing principle in place or removes at least as much text as it adds (unmeasured)

## History
- 2026-11-16 b61: created from arXiv 2608.11095; no idea covered why instruction files only grow or how to make lines retirable
- 2026-11-16 b61: refined with the AGENTS.md census (arXiv 2610.31715); statement unchanged
- 2026-11-16 b64: skill-upkeep-mostly-additive (evidence+) attached from the skill-evolution mining study; statement unchanged
- 2026-11-16 f-b61: overlaps relation to scaffolding-expires-with-the-model (verifier b61, log 9413): that idea already prescribes recording each aid's failure and retiring it; the statement already says only what this one adds, so unchanged
- 2026-11-17 b110: refined with the PRarena repo study; statement unchanged
- 2026-11-17 b111: refined with the AGENTS.md spec site study; statement unchanged
- 2026-11-17 f-b110: PRarena line removed (verifier b110, log 15587): one reason for a whole checklist, kept in the agent's own AGENTS.md, is the topic of this idea, not an instance of a per-line reason hidden from the agent; statement unchanged
- 2026-11-17 m-b111: aavetis__PRarena line removed again: f-b110 removed (verifier b110, log 15587) it, and a parallel-lane merge brought it back; statement unchanged
- 2026-11-17 f-b111: agents.md line marked as the contrary placement (verifier b111, log 15771): its reason is stated in the agent's own file, in the agent's view; unmarked, it read as an instance; statement unchanged
- 2026-11-17 f-b124: Implementations line from the AgentSight repo study (verifier b124 missed item, one-in-one-out rule); statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/11 (review/verification-11-metadata-2026-11-26.json): relation why (to exceptions-retire-by-check)
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-idea-rewordings-2026-11-27.md); relation why (to scaffolding-expires-with-the-model) revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-metadata-2026-11-27.json); relation why (to exceptions-retire-by-check) revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
