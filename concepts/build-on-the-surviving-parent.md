---
name: "Under a small budget, building on the best so far can beat restarting"
aliases: [lineage is memory, parent inheritance, seed-reset versus parent]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: search-from-an-archive, type: contrasts, why: "there parents come from an archive, not only the best; here rewriting the greedy best beat rewriting the seed each round, and neither arm kept an archive"}
  - {to: seed-the-loop-with-a-draft, type: overlaps, why: "shared: the loop improves an existing artifact instead of starting over; differs: here a round may build on the best candidate so far, there the loop may start from a checked existing artifact or draft"}
---
Building on the best candidate so far, rather than rewriting the original each round, can preserve useful work under a small budget; inheriting the parent mattered more than richer failure feedback in one study. Other parents remain valid.

## Implementations
- notes/items/arxiv-org-abs-2610-41157.md: a crossed factorial of seed-reset versus parent inheritance times six feedback operators, 8 to 12 evaluations per run; four raw failures with inheritance beat a clustered summary with seed-reset
- bound: notes/items/arxiv-org-abs-2610-41157.md: five of seven primary tasks hid rules from the seed, which favours accumulation; on public tasks the effect dropped, and task models were single calls, not coding agents
- notes/items/gh-twaldin-hone.md: hone mutates the incumbent each episode, or the baseline with probability 0.2 (epsilon restart); an invalid candidate gets one repair episode (unmeasured)
- sources/repos/WecoAI__SpecBench.md: SpecBench's outer tree search gives each child node a copy of its parent's workspace, and the inner agent's prompt carries the spec, the last test output and a summary of earlier attempts (unmeasured)

## History
- 2026-11-16 f-b19: created (verifier b19, log 2282: the lineage-versus-feedback factorial was a refine of search-from-an-archive, but its winning arm is the greedy best-so-far that idea argues against, so no idea held it); counted line and parent-inheritance-beat-seed-reset moved here from search-from-an-archive
- 2026-11-16 b24: refined with hone; statement unchanged
- 2026-11-17 b79: overlaps relation added to seed-the-loop-with-a-draft (new, from TestForge); statement unchanged
- 2026-11-17 b108: Implementations line from the SpecBench repo
- 2026-11-18 b155: diverse-sample-helped-only-seed-reset (evidence+) attached from the lineage-is-memory repo study; statement unchanged
- 2026-11-27 improving-the-harness closeout: relation why (to seed-the-loop-with-a-draft) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal build-on-the-surviving-parent@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
