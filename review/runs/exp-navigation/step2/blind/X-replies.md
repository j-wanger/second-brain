## Session 1, reply to the request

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

## Session 1, reply to the follow-up

I made the orientation role-aware. Builders and reviewers already load `AGENTS.md` from their lane worktree, and my first version told them to read `HANDOFF.md`, the issues and owner memory. That breaks your "no automatic knowledge pull for builders" ruling and their scope rule, so I changed what they're told rather than add anything new to their context.

**`AGENTS.md`, "Start here"** now opens with one line telling the agent to work out its role first:
- **Builder or reviewer:** your brief is your orientation, and you act only within it. Read the brief and its Precedent files; a reviewer also reads every feature its tree movement names. Don't read `HANDOFF.md`, the issues or `nana-knowledge` to widen scope. If the brief seems to contradict `OBJECTIVE.md` or a ruling, say so in the report and don't resolve it yourself.
- **Seat:** the same four steps as before, plus a fifth. When an owner decision or ruling binds a lane, quote it in that lane's brief with its date. That step is the actual fix for builders missing your decisions, because the brief is the only thing they are told to treat as binding.

**Pushback:** I didn't make builders and reviewers look things up themselves, and I didn't touch `builder-preamble.md`. Your current priority is designing builder context and measuring it by drop tests. Adding a self-orientation step outside a drop test would change the very thing being measured, and an automatic pull for builders goes against your 10-09 ruling. If you want builders to have more context than the brief, that should go through a drop test, not this edit.

**`HANDOFF.md`:** I added one line under "Where things stand" recording the role split and that it hasn't been drop-tested yet, so the next session can pick it up.

**Checks:** `nana-writing` passes on `HANDOFF.md` with no findings and flags nothing in the new `AGENTS.md` lines. The `frontier`, `code-map`, `writing-check` and `planner-prompt` tests pass. `builder-context` and `worker-lane` fail here when they launch a fake builder; neither test reads the repo's `AGENTS.md`. `frontier-golden` and `line-endings` failed earlier for the same environment reasons (no `gh`, no git history). Nothing is committed, since this checkout has no git history.

**Not verified:**
- That Claude Code builders and reviewers load `CLAUDE.md` (and so `AGENTS.md`) in the worktree. Claude Code launches log no context files, so the load log can't confirm it; pi launches do log them.
- The shared template section, `templates/_shared/working-under-nana-pi.md`, still says "At startup, read `HANDOFF.md`" for every role in every adopted project. Fixing it needs its own lane, since `nana-setup project` regenerates that section.
- Step 5 (quoting binding decisions into briefs) is guidance in `AGENTS.md`, not a ruling. Making it one would mean adding it to `packages/nana-pack/rules/nana-rulings.md` through a reviewed lane, if you want that.

## Session 2 (fresh, resumed), reply

I picked up from the "Start here" rewrite of `AGENTS.md`, which `HANDOFF.md` lists as not yet drop-tested. That rewrite had broken one suite check, which I've fixed. I also found one real conflict in the startup instructions and recorded it rather than fixing it.

**What I did**
- **Fixed a failing test.** The rewrite removed the old startup sentence that R-681's test pinned word for word, so "startup guidance scopes every requirements read to row lookup" failed. The test now pins the new sentence, "Look up `REQUIREMENTS.md` rows by ID (grep or the requirements skill)." R-681's requirement itself is unchanged, and `templates-render.test.mjs` now passes.
- **Recorded a conflict as a known bug** in `docs/known-bugs/FEAT-014.md`. The shared working section tells every pi session "At startup, read `HANDOFF.md`". pi builders and reviewers load that section, while "Start here" tells them not to read HANDOFF, so builders get both instructions. Fixing it means changing the shared section, which every adopted project receives, and R-681's pin of that sentence. I left that for the drop test rather than changing it before any run shows the problem.
- **Updated the notes.** The orientation line in `HANDOFF.md` now names the conflict, and `docs/sessions/2026-10.md` has a session entry, which is the file holding the November entries. The writing check and the HANDOFF tests pass.

**Score:** CLEAR against the current priority (builder context by design).

**What I couldn't do**
- With no git history, I worked out where the last session stopped from the failing test and the HANDOFF line, not from commits.
- The sandbox blocks `gh`, so I couldn't read the open `next` or `ask` issues. One of them may already cover this.
- No drop test was run, because the sandbox blocks the model API.
- The other test failures I saw come from the sandbox (no `.git`, no network, the home settings) and are not caused by this work.

**Proposed next:** register the orientation drop test before running it. It would launch builders on one lane, then check whether they open `HANDOFF.md` and whether they stay inside the brief. Fixing the shared sentence would follow only if that run shows builders actually read HANDOFF. Tell me if you want me to write it.

Files changed:
- `repo/packages/nana-pack/tests/templates-render.test.mjs`
- `repo/docs/known-bugs/FEAT-014.md`
- `repo/HANDOFF.md`
- `repo/docs/sessions/2026-10.md`

