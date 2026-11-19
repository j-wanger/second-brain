# Catch-all consolidation (assessment 2026-11-18; integrity check I4)

A catch-all idea holds far more findings than its theme's median, because resolvers attached items by topic rather than by the idea's own claim (b168 found many such items misfiled). Your job: for ONE catch-all idea, decide for every attached item whether it belongs there, and propose where the rest go. Read-only: write only review/consolidate/<slug>.json. Do not run git.

1. Read the idea (concepts/<slug>.md): its statement is the claim. An item belongs only if it carries out, tests, supports or limits THAT claim, with a comparison that matches it (rule 8 of review/promote/BRIEF.md). Topic overlap is not enough.
2. List every evidence item attached to it (grep -l "to: <slug>," evidence/*.md). Read each statement (and its Sources line when needed).
3. For each item that does not belong: ./sb find its statement and pick the idea (or technique, for a finding about one technique) whose claim it bears on. Decide keep_old true only when it ALSO bears on this idea's claim. If no idea fits, mark it "gap" with what idea is missing.
4. Cluster the "gap" items and the items that fit only loosely. Where a cluster names one design decision with at least two independent sources and passes the admission test in PROCESS.md line 29, propose a new child idea (slug, statement at most 40 words, theme, hub, parent = this idea or none) with its members. Apply rules 5-8 of review/promote/BRIEF.md.
5. Output JSON: {"idea": slug, "statement": ..., "items_total": n, "keep": [slug...], "moves": [{"item", "to", "as", "keep_old", "why"}], "new_ideas": [{"slug","statement","theme","hub","parent","members":[{"item","as"}],"independent_sources":[...]}], "gaps": [{"item","missing"}], "proposal_reword": optional text if the statement should change (signed ideas: say so; never edit)}.
Report counts: kept, moved, into new ideas, gaps.

## Rules added after b169 (bad rate 0.194, 52 of 57 wrong lines "use"; verify-b169.jsonl)
6. Before removing an item from the catch-all, read the catch-all's History for ideas it absorbed (merged children) and its named checks: an item that bears on an absorbed claim or a named check stays (keep_old true).
7. Before moving an item, read its status, merged_into and History: a dropped or merged item is not moved, and an earlier verifier or owner ruling on its placement stands unless you cite new evidence.
8. After the new ideas of the pass are drafted, re-run ./sb find for every move target against them: an item that fits a new idea goes there, not to the older target chosen before it existed. Merged twins move together.
9. A sign change needs the source's own delivery and comparison read (on-demand file vs always-loaded content), not the item statement alone.
10. If a proposed idea fails admission, its members return to where they were; never park them on an idea whose claim they contradict.
11. Each parallel helper or verifier writes only to its own scratch folder.

## Rules added after b170 (bad rate 0.05, down from 0.194 in b169; verify-b170.jsonl)
12. A new idea's Implementations lines must not restate a technique or finding attached from the same note; keep the item, drop the line.
13. Rule 5 also runs ./sb find on each key clause of the new statement, not only the whole statement, and on the new idea's sibling ideas; record an overlaps relation for each sibling that shares a clause.
14. A finding moves onto a technique only if it measures how well that technique works (PROCESS step 4); a "case to avoid" that never used the technique stays on the idea.
