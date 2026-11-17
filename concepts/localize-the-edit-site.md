---
name: Locate the part behind a failure before editing it
aliases: [edit-site localization, action spectrum, fault localization for skills]
kind: process
parent: reflect-only-on-fixable-failures
io: {input: "repeated passing and failing runs under the current skill or prompt", operation: "score each action by how specific it is to failing runs, map the top ones to lines of the skill", output: "edit sites with evidence, one proposal each"}
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: small-shards-localize-failures, type: borrows_from, why: "both make a failure point to the part that caused it; that one splits the change, this one contrasts failing and passing runs"}
  - {to: split-proposal-from-credit, type: overlaps, why: "shared: finding which part moved the outcome; differs: this one contrasts failing and passing runs inside one prompt, that one assigns an end score across stages"}
  - {to: refine-callees-before-callers, type: overlaps, why: "shared: an edit that fixes one target can break another; differs: there the cure is locating the edit site, here ordering edits across dependent parts"}
---
Applied to choosing the edit: locate the part of the skill or prompt behind a failure by contrasting actions in failing and passing runs, and edit only there. Rewrites from whole-run feedback fix one task and break others.

## Implementations
- notes/items/arxiv-org-abs-2610-11858.md: SkillMorph scores normalized actions by Ochiai over three runs per task, maps the top 10 to skill line ranges, and merges one proposal per site; same model runs agent and evolution, no public code
- notes/items/arxiv-org-abs-2608-06153.md: GSE argues that appending one skill update per failed trace breaks assumptions other skills rely on and fragments the bank into narrow rules (unmeasured)

## History
- 2026-11-16 b27: created from SkillMorph as a child of reflect-only-on-fixable-failures; it adds where in the edited part to change, found by contrast with passing runs
- 2026-11-16 b55: overlaps relation added to split-proposal-from-credit (new, MIPRO)
- 2026-11-16 b56: refined with GSE; statement unchanged
- 2026-11-16 b56: overlaps relation to refine-callees-before-callers added (SpecForge); statement unchanged
