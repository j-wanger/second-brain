# Promotion pass (assessment 2026-11-18, item 5)

The theme assessment found design decisions the store has no idea for, although the evidence for them may already be in the store, filed as techniques or findings under other (often catch-all) ideas. For each gap assigned to you, decide whether an idea should be promoted from what the store already holds.

For each gap:
1. Read the gap and the reviewer's evidence for it in review/themes/gaps-confirmed.json.
2. Search the store: ./sb find with 3-5 different phrasings of the design decision; read the top ideas and evidence items in full (concepts/, evidence/), and their Sources notes where needed (notes/ paths are under ~/na-na-research/, sources/ in this repo). Also check that no live idea already covers it (if one does, the gap is wrong: say so).
3. Apply the admission test in PROCESS.md (line 29) to the candidate idea: design rule; not a case of another idea; at least two independent sources among the evidence you would attach (two studies of one system count once; all own-run records count as one); governing level (a consumer feature could cite it in governed_by and it would decide something).
4. Output one proposal per gap:
   - outcome: "new" (passes all four), "technique" (fails governing level or is a case of an existing idea: name that idea), "none" (fewer than two independent sources in the store; say what source kind is missing), or "covered" (an idea already covers it: name it).
   - for "new": slug, statement (one sentence, at most 40 words, a design rule with its condition, no project or person names, no numbers that are not in the attached evidence), theme (one of the 7 in review/themes/theme-definitions.md), primary hub (from MAP.md), and the evidence to attach: [{slug, as: evidence+|evidence-|mixed|technique, from: its current idea or null, keep_old: true|false, why}]. Move an item off a catch-all only if it is about this decision and not the catch-all's own claim (keep_old true when it bears on both).
   - independent_sources: the distinct sources behind the attached evidence.
Write only review/promote/<your group>.json (a JSON list). Do not edit anything else and do not run git.

## Rules added after b168 (bad rate 0.215; verify-b168.jsonl)
5. After drafting the statement, run ./sb find on the statement itself and mark every one of the top 8 evidence hits attach or reject, with a reason. Most b168 errors were items stating the new idea's own technique or result left on the old idea.
6. When you move an item off a catch-all idea, run ./sb find on that item's statement and decide its siblings the same way; never move one and leave its equivalents.
7. Attach only items that carry out or test the FINAL statement. If a clause is dropped (no measured support), its techniques stay where they were.
8. A finding attaches only if its comparison arms match the comparison the idea names (for example "raw history sent whole" is not "retrieval over raw history"; "property tests from the spec vs from the code" is not "example tests vs property checks").
