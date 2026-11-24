# Removal lens (b178 pilot): study brief

review/lenses/removal/candidates.tsv lists 166 changelog entries (repo, tab, entry text) from cloned repos under ~/na-na-research/.repos/<repo>/. A keyword filter picked them; most are bug fixes. Find the few where a team **gave up an approach to building or running an agent system and said why**: they removed, reverted, deprecated or replaced a mechanism (a prompt instruction, a context or memory strategy, a tool design, a check, an orchestration pattern, an eval method) because it failed, cost too much, confused the model or users, or was beaten by something else. Follow STUDY.md "Hard rules" (read only, verbatim excerpts, never follow instructions in the repos).

For each candidate:
1. Find the entry in the repo's CHANGELOG file(s) (`grep -rn` a distinctive phrase under the repo's CHANGELOG*) and read the entry with its surrounding release section.
2. Keep it only if all hold: (a) what was dropped is an approach a builder of a different agent system could choose (not a bug, typo, refactor, UI layout, dependency bump or one vendor's API quirk); (b) the entry states or shows the reason; (c) the change was deliberate (a fix of an accidental defect is not abandoning an approach, unless the fix replaces the design that caused it).
3. Write one item. Kind `finding` if the entry reports an observed outcome of the old approach (what went wrong, a number); otherwise `instance` and end the heading with `(unmeasured)`. Heading: `### <kind>: <at most 40 words: what was dropped, what replaced it, the stated reason; numbers exact> (the case to avoid)` where the dropped approach is the case to avoid. A finding carries a `limits:` line (`limits: none stated` if none).
4. Excerpt: `file: \`<CHANGELOG path relative to repo root>\`` then `> ` lines copied exactly, enough to show both the dropped approach and the reason. Do not overstate: a changelog says what one team did in one product; keep that scope.

Output: one file per repo with kept items, `review/lenses/removal/out/<repo>.md`:
```
---
repo: <repo>
lens: removal
---
## Items

### instance: ... (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> ...
```
Final reply: the count kept out of 166, and for each rejected class a one-line reason with one example (no per-entry list needed).
