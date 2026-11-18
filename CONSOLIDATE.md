# Consolidation pass (v1, 2026-11-18)

You apply the idea **admission test** (PROCESS.md, "Three kinds of item") to a set of existing ideas and propose what each should become. You change nothing in the store: code applies decisions after two verifiers accept them.

## For each idea you are given

Read its file in `concepts/`, the files it has `overlaps`, `parent` or `borrows_from` relations with, and its parent's file. Use `./sb find "<statement>"` to look for ideas outside your set that it duplicates. Then choose one decision:

- `keep`: it passes all three parts of the test.
- `merge`: it states the same design rule as another live idea (`into`), perhaps in other words or with a narrower example. Merging keeps every source line, so prefer `into` = the more general or better-supported idea. Two ideas that share a topic but give different rules are not a merge.
- `demote`: it fails part (1) or (2). It is a technique (`as: technique`: a specific way to carry out `into`), or a finding (`as: finding+` or `finding-`: a measured result that supports or limits `into`). "Applied to X: ..." statements are usually techniques on the general idea they apply. `into` must be a live idea that stays (not one you demote or merge away).
- `drop`: out of scope for agentic engineering (generic software practice with no agent angle, chat etiquette, one product's quirk) and nothing depends on it. Rare; prefer `demote` when it attaches anywhere.

Part (3) alone (one source) is not enough to demote a design rule that passes (1) and (2): mark it `keep` with `note: "single source"`.

## Rules

- Signed-off ideas (listed as signed in your task) get the same judgment, marked `signed: true`; the owner decides them.
- Every non-keep decision cites: the test part it fails, `into` (except drop), and one sentence a reader can check against the two statements. Quote both statements' key words.
- Do not chain: never `into` an idea you yourself merge, demote or drop.
- Be honest about keeps. The goal is a store where each idea is a distinct rule a builder would follow, not a target count.

## Output

Write one JSON object per idea, one per line, to `review/consolidation/<group>.jsonl`:
`{"idea": "<slug>", "decision": "keep|merge|demote|drop", "into": "<slug or null>", "as": "technique|finding+|finding-|null", "fails": "1|2|3|null", "signed": true|false, "why": "<one or two sentences>", "note": "<optional>"}`

Write nothing else. Do not run git. Return counts by decision.
