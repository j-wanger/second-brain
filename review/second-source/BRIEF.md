# Second-source pass (b176, 2026-11-22)

Part 3 of the admission test (PROCESS.md line 29) asks every idea for at least two independent sources, or the owner's signature. 33 unsigned live ideas rest on one source: their own lines cite one source, and no evidence item from another source supports them. For each idea assigned to you, either find the second source or say what the idea should become. Read-only: write only the output file named in your prompt. Do not run git, `./sb log`, or anything that writes.

For each idea:
1. Read concepts/<slug>.md: the statement is the claim. Read its one source item (the cited note: notes/ paths are under ~/na-na-research/, sources/ paths in this repo).
2. Search for a second source that independently supports THE CLAIM (not only its topic):
   - the store: `./sb find "<phrasing>"` with 3-5 phrasings of the design rule, and of its key clause; read the top ideas and evidence items in full;
   - the notes: `grep -ril` for the rule's distinctive terms under ~/na-na-research/notes/items/ and sources/repos/; read the matching item in full.
   Independent: a different system, paper or author. An older research note and a repo study of one repository count once; two papers by one group on one system count once; all own-run records (sources/runs/) count as one.
3. Decide one outcome:
   - `line`: a note gives a second independent case of the rule. Give: source path, a verbatim quote of at most 40 words from it that shows the rule (code checks it), and an Implementations line of at most 40 words in the store's style ("- <path>: <what that system does>, <label>"; label `(unmeasured)` unless the source measures it, `(the case to avoid)` for a counterexample). Every number in the line must appear in the source. Do not overstate: keep the source's scope, frequency and certainty.
   - `attach`: an existing evidence item from another source already carries out or supports the claim (its comparison matches the claim: rule 8 of review/promote/BRIEF.md). Give its slug, `as` (technique | evidence+ | mixed), whether it should also stay on its current idea (keep_old), and why.
   - `demote`: no independent second source exists. Name the existing idea this one is a case of or refines (its parent, or the nearest idea whose claim covers it), and whether it becomes a `technique` or a `finding+`/`finding-` there. The parent's claim must cover it; topic overlap is not enough.
   - `merge`: another live idea states the same rule. Name it.
   Prefer `line` or `attach` only when the second source really bears on the claim; a forced second source is worse than a demotion.
4. Output a JSON list, one object per idea: {"idea", "outcome", "source", "quote", "line", "evidence", "as", "keep_old", "parent", "into", "why", "searched": ["the phrasings and greps you ran"]}. Leave fields that do not apply null.
