I added a short orientation file, `ORIENTATION.md` (about 140 words), and set things up so a new seat reads it before anything else.

**What changed**
- **`ORIENTATION.md` (new):** it says what nana-pi is for and points to `OBJECTIVE.md` for the dated objective and current priority. A table shows where each kind of decision lives: your rulings, the current state in `HANDOFF.md`, the `next`/`ask` issues and your replies on them, `AGENTS.md`, the seat guide, requirement rows and the feature tree, known bugs, and the desk contract. It then lists how to find more: grep for `the owner, 20`, the lane folders in `docs/reviews/`, `docs/sessions/`, the code map and `nana-knowledge query`. It points to where decisions are and copies none of them, so it shouldn't go stale the way HANDOFF did.
- **`CLAUDE.md`:** now `@ORIENTATION.md` then `@AGENTS.md`, so a Claude Code seat loads the orientation first without being told.
- **`AGENTS.md` line 7:** a pi seat doesn't load `CLAUDE.md`, so I added "Start with `ORIENTATION.md` …" to the front of the existing Startup line. I kept it on the same line for two reasons: a test (R-681) checks the existing Startup line's wording, and comments in `lane-class.mjs` and `lane-class-config.mjs` point to `AGENTS.md:94`.

**Checks:** the new file passes `nana-writing`, every path it names exists, and the related tests (`templates-render`, `frontier`) pass. I couldn't run `identity-scan` because it needs git and this checkout has none; I checked by hand that the file has no names, handles or hostnames. Nothing is committed.

**Problem I found but didn't fix — your call:**
- **`HANDOFF.md` and `OBJECTIVE.md` disagree.** HANDOFF says "No `OBJECTIVE.md` here" and gives the priority as discovery (2026-10-27, review 11-10). `OBJECTIVE.md` exists and sets a newer priority: role context by design, builder first (2026-11-02, review 11-16). The discovery line may still be the umbrella program's priority, so I didn't rewrite HANDOFF. For now the orientation names the mismatch and tells the seat to raise conflicts like this with you rather than pick one. Should HANDOFF be corrected so `OBJECTIVE.md` wins?

**Other notes:**
- The knowledge index in this environment is empty (0 files), so every search found nothing. I worked from the repo files.
- Your 2026-10-28 ruling says the seat brings you two or three readings of a request before planning new capability. I treated this as a small doc change you had asked for directly, so I didn't do that step.
- No test pins the orientation. If you want one, it would be a requirement row plus a check that `CLAUDE.md` imports the file and that every path in it exists.