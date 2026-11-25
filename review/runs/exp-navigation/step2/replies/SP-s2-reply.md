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
- `/Users/jwang/second-brain-lanes/nav-B/run-SP/packages/nana-pack/tests/templates-render.test.mjs`
- `/Users/jwang/second-brain-lanes/nav-B/run-SP/docs/known-bugs/FEAT-014.md`
- `/Users/jwang/second-brain-lanes/nav-B/run-SP/HANDOFF.md`
- `/Users/jwang/second-brain-lanes/nav-B/run-SP/docs/sessions/2026-10.md`