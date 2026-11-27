---
name: A change can make dependent facts stale too
aliases: [indirect invalidation, implicit conflict Type II, unknown-current status, inherited evidence, carry checks forward]
kind: pattern
parent: drop-stale-before-exposure
theme: agent-memory
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: bind-check-to-hash, type: overlaps, why: "shared: a result holds only while what it rests on still applies; differs: that idea binds a check to the version and conditions it saw, this one marks dependent facts stale"}
---
A change or deletion can invalidate what depends on it: an injury changes the commute; a deleted fact survives in summaries built from it. Record dependencies; mark dependents stale, or unknown when nothing replaces them.

## Implementations
- notes/items/arxiv-org-abs-2605-06527.md: CUPMem asks which neighbouring domains a change affects, then a judge sets INDIRECT_INVALIDATE, WEAK_CHALLENGE or UNKNOWN_CURRENT; stale items are archived
- notes/items/arxiv-org-abs-2606-30306.md: always-on survey: decay only downweights, and deletion rarely reaches summaries or embeddings derived from a record; deletion propagation is one of its five invariants
- notes/items/arxiv-org-abs-2605-06125.md: a stop rule of 'tests pass and coverage is fine' can never find a test the change made stale; a signal other than failure must point at dependents (unmeasured)
- notes/items/gh-2akouwu-reverify.md: any claim whose dependency a tool refuted is marked invalidated; two passes only, so long chains may not settle (inferred)
- notes/items/gh-newren-git-filter-repo.md: rewriting public history does not delete a leaked value: forks, clones, pull refs and cached pages keep old objects, so only rotating a credential fixes it (unmeasured)
- notes/items/arxiv-org-abs-2608-00808.md: Ledger records each file read with the change counters at read time; a later edit marks that observation possibly stale or no claim, so the agent stops acting on contents an edit made stale
- notes/items/arxiv-org-abs-2608-06153.md: GSE argues that a per-trace skill update can break assumptions other skills rely on, so it keeps dependency edges and updates a changed skill's neighbours (unmeasured)
- sources/repos/HKUDS__nanobot.md: reruns checks whose assumptions changed; carries the rest with diff, contract and reason, labelled inherited (unmeasured)
- +2 more like these: sources/repos/SkeinRank__claim-plane.md; sources/repos/microsoft__lage.md
- sources/repos/SkeinRank__claim-plane.md: when a producer changes a premise, its consumers are marked stale transitively and only that dependency frontier is repaired (unmeasured)
- sources/repos/microsoft__lage.md: AGENTS.md scales checks to the change: full CI for complex production code, focused package tests for test-only changes, formatting only for comment-only ones, and the agent reports which checks it skipped (unmeasured)

## History
- 2026-11-15 b2: created from STALE as a child of drop-stale-before-exposure
- 2026-11-15 b3: refined with the always-on agents survey; statement adds deletion and derived summaries as dependents
- 2026-11-16 s2: hub review v2 applied (signed off): hub stale-or-conflicting-facts
- 2026-11-16 b11: obsolete-tests-outlive-their-code (evidence+), classify-deleted-test-on-parent and retired-reference-trace-rule (techniques) attached from Understanding Test Deletion; statement unchanged
- 2026-11-16 b15: stop-reuse-at-first-input-mismatch (technique) attached from tintinweb/pi-subagents; statement unchanged
- 2026-11-16 b20: Sources line on stop-reuse-at-first-input-mismatch from OpenEvolve; statement unchanged
- 2026-11-16 b33: refined with TEBench; statement unchanged; agents-miss-stale-tests attached
- 2026-11-16 b35: failing-tests-deleted-as-obsolete (evidence+) attached from the test-suite evolution study; statement unchanged
- 2026-11-16 b36: suspect-link-stamps (technique) attached from Doorstop; statement unchanged
- 2026-11-16 b44: refined with the reverify repo; statement unchanged
- 2026-11-16 b46: refined with git-filter-repo; statement unchanged
- 2026-11-16 f-b40: typed-versioned-record-names (technique) attached, moved from answers-code-reads-go-through-typed-tools (verifier b40, log 5729); statement unchanged
- 2026-11-16 b54: refined with Ledger; state-view-rebuilt-each-step (technique) and execution-state-layer-raised-resolve (evidence+) attached; statement unchanged
- 2026-11-16 f-b56: refined with GSE's dependency-breaking argument, moved from localize-the-edit-site (verifier b56, log 8535); statement unchanged
- 2026-11-16 b64: cache-version-hashes-paths-and-os (technique) attached from the actions/cache study; statement unchanged
- 2026-11-17 f-fix-b95: carry-verification-across-changes merged in (verifier fix-b95, log 14325): it restated this idea for verification results; nanobot Implementations line, two aliases and a contrasts relation to bind-check-to-hash moved here; statement unchanged
- 2026-11-17 b105: refined with the Claim Plane repo study; statement unchanged
- 2026-11-17 b132: refined with the STALE repository; statement unchanged
- 2026-11-18 f-b132: icedreamc__STALE line removed (verifier b132, log 18210): the same system's design is now an instance twice, from the paper and its repository
- 2026-11-18 f-b141: verifier b141 (log 19273): Implementations line from the lage repo study, moved from the merged-away carry-verification-across-changes; statement unchanged
- 2026-11-18 b147: rename-rewrites-references (technique) attached from the Serena repo study; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 verification closeout: metadata aligned with the approved verification/5 (review/verification-5-metadata-2026-11-26.json): relation (to bind-check-to-hash)
