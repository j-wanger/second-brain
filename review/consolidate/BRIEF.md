# Catch-all consolidation (assessment 2026-11-18; integrity check I4)

A catch-all idea holds far more findings than its theme's median, because resolvers attached items by topic rather than by the idea's own claim (b168 found many such items misfiled). Your job: for ONE catch-all idea, decide for every attached item whether it belongs there, and propose where the rest go. Read-only: write only review/consolidate/<slug>.json. Do not run git.

1. Read the idea (concepts/<slug>.md): its statement is the claim. An item belongs only if it carries out, tests, supports or limits THAT claim, with a comparison that matches it (rule 8 of review/promote/BRIEF.md). Topic overlap is not enough.
2. List every evidence item attached to it (grep -l "to: <slug>," evidence/*.md). Read each statement (and its Sources line when needed).
3. For each item that does not belong: ./sb find its statement and pick the idea (or technique, for a finding about one technique) whose claim it bears on. Decide keep_old true only when it ALSO bears on this idea's claim. If no idea fits, mark it "gap" with what idea is missing.
4. Cluster the "gap" items and the items that fit only loosely. Where a cluster names one design decision with at least two independent sources and passes the admission test in PROCESS.md line 29, propose a new child idea (slug, statement at most 40 words, theme, hub, parent = this idea or none) with its members. Apply rules 5-8 of review/promote/BRIEF.md.
5. Output JSON: {"idea": slug, "statement": ..., "items_total": n, "keep": [slug...], "moves": [{"item", "to", "as", "keep_old", "why"}], "new_ideas": [{"slug","statement","theme","hub","parent","members":[{"item","as"}],"independent_sources":[...]}], "gaps": [{"item","missing"}], "proposal_reword": optional text if the statement should change (signed ideas: say so; never edit)}.
Report counts: kept, moved, into new ideas, gaps.
