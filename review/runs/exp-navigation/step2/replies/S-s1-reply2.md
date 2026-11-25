Builders and reviewers now get the orientation too. Every role reads the same page, with a section for each role. No builder, reviewer or drop test has used it yet, so I don't know whether it helps them.

**What changed**
- **The page moved to `docs/orientation.md`**, since it's no longer just for the seat. It's about 3.4 KB:
  - **Shared part for every role:** what nana-pi is for now, and a smaller table of where decisions live (rulings, `OBJECTIVE.md`, lane plans, requirement rows by ID, known bugs, code map).
  - **Seat section:** the seat-only things from before — `HANDOFF.md`, the `ask`/`next` issues and their replies, `nana-knowledge query`, "search before you propose", and the roster command.
  - **Builder section:** the brief and the builder preamble are what bind it, and the page adds no rules. The binding decisions are in the brief: its requirement rows, its Precedent files and its feature's known-bug file. It reads the lane plan when the brief leaves a choice unclear. If the brief conflicts with a ruling, row or plan, it reports the conflict instead of choosing.
  - **Reviewer section:** the bar is the review standard the launcher adds. It judges against the brief, the lane plan and the rows and rulings they name. It reads the features the tree-movement note in its prompt names and the known bugs added with it, and reads files only in its own checkout.
- **`AGENTS.md`:** the pointer line now tells every role to read the page first. Builders and reviewers both start in a checkout that loads `AGENTS.md`, so the line reaches them. The Startup line the test checks is unchanged, and that test still passes.
- **`HANDOFF.md`:** one line under "Where things stand" records the page and that no reviewer or drop test has seen it yet. The handoff writing and structure checks pass.

**Decisions you may want to overrule**
1. **I didn't touch the builder preamble or the review standard.** Tests check both, and changing them means a lane through builder and reviewer. The page only points at them.
2. **Builders and reviewers aren't sent to owner memory.** Your rulings give builders no automatic knowledge pull and hold memory delivery. So the page says the seat carries your decisions into the brief, and a builder reports conflicts instead of searching memory.
3. **This works against the current priority.** The priority is to change builder context one kind at a time and measure each change with drop tests. This change adds a new kind to builder and reviewer context without measuring it. The drop tests should treat the page as its own kind and test it before it lands.

**Still open from the first pass**
- `HANDOFF.md` and `OBJECTIVE.md` still disagree on the current priority. `HANDOFF.md` also says there is no `OBJECTIVE.md`, and that seat memory delivery "is building" while the objective says it is held.
- Your 11-03 note about pausing nana-pi development hasn't been resolved.
- There's no git here, so nothing is committed or reviewed. I couldn't post these questions as issues either.