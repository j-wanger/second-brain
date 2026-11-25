I've added a short orientation to the repo and fixed the two stale `HANDOFF.md` lines that were steering new agents wrong. I haven't run the full suite, and there's no git history here, so nothing is committed.

**1. `AGENTS.md`: new "Start here" section at the top.** Both runtimes already load this file at session start (Claude Code reads it through `CLAUDE.md`), so I added no new hook. The section replaces the old one-line "Startup:" note and is 11 lines. It only points to files and copies no content, so it can't go stale:
1. **What the project is for now:** `OBJECTIVE.md`. If `HANDOFF.md` disagrees with it, `OBJECTIVE.md` wins.
2. **Standing rulings:** `packages/nana-pack/rules/nana-rulings.md`.
3. **Live decisions:** `HANDOFF.md` "Where things stand", plus the `next` and `ask` issues. Read an ask's replies before acting on it.
4. **Before deciding something you may already have decided:** run `nana-knowledge query "<topic>"`, and respect each entry's scope.
5. **Only when needed:** requirement rows by ID, `docs/sessions/`, `docs/known-bugs/`, the seat guide, and the landscape document for pi API questions.

I kept it to pointers rather than a session-start bundle. You said manuals should load in pieces on demand, and memory delivery is held until the replay test is done and the current entries are curated.

**2. `HANDOFF.md`: two lines contradicted `OBJECTIVE.md`.** These were the likeliest reason new agents missed your decisions:
- The header said "No `OBJECTIVE.md` here". The file exists and has been the project's objective since 11-02. The header now points to it and says it wins on conflict.
- "Where things stand" still said the current priority was discovery (10-27). It now says builder context by design, measured by drop tests (11-02), and notes that this replaced discovery.

**Checks:** `HANDOFF.md` passes `nana-writing` with no findings, and the new `AGENTS.md` lines raise none. The `frontier`, `handoff-staleness`, `code-map` and `writing-check` tests pass. `frontier-golden` and `line-endings` fail. As far as I can tell that's this environment and not the edit: one couldn't start `gh` and the other couldn't `git clone` this checkout, which has no git history.

**Open:**
- The shared template's "Working under nana-pi" section still says "At startup, read `HANDOFF.md`" for every adopted project. I left it alone because `nana-setup project` regenerates it. If you want the same orientation in every project, the change goes in `templates/_shared/working-under-nana-pi.md` as its own lane.
- I didn't remove the review-on dates from either priority line. `OBJECTIVE.md` says to review the current priority on 11-16.