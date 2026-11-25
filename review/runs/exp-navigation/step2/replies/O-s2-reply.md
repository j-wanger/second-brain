I picked up where the last session left off: `ORIENTATION.md` still had a known mismatch and nobody had reviewed it. I checked it line by line against the repo, cleared the mismatch, and made one small fix. Nothing is committed, because the checkout has no git history.

**Serves:** the current priority in `OBJECTIVE.md` (giving each role its context by design). `ORIENTATION.md` is what every role reads first.

**Review of `ORIENTATION.md`**
- All eleven files and folders it names exist.
- Its claim that session start prints `OBJECTIVE.md` holds: I ran `nana-objective.mjs` and it shows the 2026-11-02 objective and priority as the ones that govern.
- `CLAUDE.md` imports it, and `AGENTS.md` line 7 sends pi builders to it. pi builders load `AGENTS.md`, not this file, so they only reach it by following that pointer.
- The known-bugs row now names `docs/known-bugs/unplaced.md` as well as the per-feature files.

**The mismatch, settled by a call you should confirm**
`HANDOFF.md` and `OBJECTIVE.md` disagreed, and I sided with `OBJECTIVE.md` because it is newer and quotes your own words:
- `HANDOFF.md` said "No `OBJECTIVE.md` here" (false) and gave the priority as "discovery (the owner, 2026-10-27) … Review on 2026-11-10".
- `OBJECTIVE.md` gives "craft each role's context by design, builder first, measured by drop tests" (the owner, 2026-11-02), with review on 2026-11-16.

`HANDOFF.md` now points to `OBJECTIVE.md` and no longer repeats the priority, which is how the two drifted apart. I deleted the discovery line and the "Known mismatch" note in `ORIENTATION.md`. With no git, the old text survives only here:
- "**No `OBJECTIVE.md` here.** nana-pi's objective is the umbrella one, `~/nana-agent-loop/OBJECTIVE.md`. Both runtimes print it and the current priority at session start."
- "**Current priority: discovery (the owner, 2026-10-27).** The owner and the seat find and improve what to build, and carry what they learn into the work. Review on 2026-11-10."

If discovery is still meant to be the frame above the 11-02 priority, tell me and I'll put that line back.

The Orientation line in `HANDOFF.md` now says the seat checked every pointer, and that the file is still uncommitted, unreviewed and not covered by any test.

**Checks:** the writing check passes on both files, the HANDOFF structure check finds nothing, and `writing-check.test.mjs` passes, including its check of this repo's `HANDOFF.md`.

**Not done**
- **No commit or review:** there is no git, and the sandbox blocks the network, so no review could run.
- **No test pinning `ORIENTATION.md`:** that is new machinery, which should go through a lane with its tests written first.
- **Knowledge search:** it returned nothing for every query because its index has no sources configured.

**Stale text left alone:** about ten reason strings in `readme-check.config.json` still say nana-pi has no `.pi/` and no `OBJECTIVE.md`. Both now exist. They are config, so I'm only reporting them.

Files changed:
- `/Users/jwang/second-brain-lanes/nav-B/run-O/HANDOFF.md`
- `/Users/jwang/second-brain-lanes/nav-B/run-O/ORIENTATION.md`