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
---
Applied to choosing the edit: locate the part of the skill or prompt behind a failure by contrasting actions in failing and passing runs, and edit only there. Rewrites from whole-run feedback fix one task and break others.

## Implementations
- notes/items/arxiv-org-abs-2610-11858.md: SkillMorph scores normalized actions by Ochiai over three runs per task, maps the top 10 to skill line ranges, and merges one proposal per site; same model runs agent and evolution, no public code

## History
- 2026-11-16 b27: created from SkillMorph as a child of reflect-only-on-fixable-failures; it adds where in the edited part to change, found by contrast with passing runs
- 2026-11-16 b55: overlaps relation added to split-proposal-from-credit (new, MIPRO)
