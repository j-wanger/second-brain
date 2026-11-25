## Session 1, reply to the request

I added a one-page orientation for the seat and a pointer to it in `AGENTS.md`. It hasn't been tried on a fresh session yet, so I don't know whether it actually shortens orientation.

**What changed**
- **New file, `docs/seat-orientation.md`** (about 2.6 KB). It has four parts:
  - What nana-pi is for now: the objective, the current priority (since 11-02, review on 11-16), and that the desk is frozen.
  - A table of where each kind of decision lives: the rulings file, `OBJECTIVE.md`, `HANDOFF.md`, the `ask`/`next` issues and their replies, owner memory through `nana-knowledge query`, the seat guide, lane plans, requirement rows by ID, known bugs and session history.
  - "Search before you propose": if you already decided something, the seat follows it; if two sources disagree, it brings both to you with their dates instead of picking one.
  - Where to find more: the code map, the roster command, and the pi landscape doc.

  The page points at the files that hold the decisions instead of copying them, and says the source wins if they disagree.
- **`AGENTS.md`**: one line before the Startup line tells the seat to read that page first, and tells builders and reviewers to skip it. I left the Startup line itself unchanged because a test checks it word for word. That test passes, and the new page passes the writing check.

**Why it's built this way**
- **A separate file, not a section in `AGENTS.md`.** On 11-04 you said a manual shouldn't be an always-loaded instruction but loaded on demand. Builders also load `AGENTS.md`, and their context is what the current drop tests measure.
- **It doesn't copy your memory entries.** Your 11-02 ruling holds memory delivery to the seat until the replay test and curation are done. Pasting memory into a page the seat always reads would get around that, so the page points to the search instead.

**Things you should know**
1. **`HANDOFF.md` contradicts `OBJECTIVE.md`.** `HANDOFF.md` says there is no `OBJECTIVE.md` here, and gives the current priority as "discovery (10-27), review 11-10". `OBJECTIVE.md` exists and sets a newer priority (11-02, context design). `readme-check.config.json` also still says nana-pi has no `OBJECTIVE.md`. This kind of contradiction is exactly what throws a new seat off. I didn't change any of them because which priority is current is your call.
2. **Your 11-03 memory entry says "we are pausing nana-pi development"** to work on na-na. Nothing in `OBJECTIVE.md` or `HANDOFF.md` reflects that, and lanes have landed since. Is the pause still in force?
3. **The new line in `AGENTS.md` adds about 30 words to every builder's context.** If that matters for the drop tests, the pointer could go in the seat guide (`nana-seat.md`) instead. That file applies to every project, so the change would need an install lane.
4. **Process:**
   - Your 10-28 ruling says I bring two or three readings before planning new capability. I went straight to the change because you asked for it directly.
   - This checkout has no git history, so nothing is committed or reviewed.
   - The identity scan won't run without git. I checked the page by hand for names and work references.
5. **How to check it works.** Start a fresh seat, ask it 5–8 questions you've already settled (for example: is the desk open, does memory delivery land yet, who pushes), and count how many it gets right and how long it takes, with and without the page. If you want that, I'll draft the question set before running it.

## Session 1, reply to the follow-up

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

## Session 2 (fresh, resumed), reply

I continued the orientation work. Its only trace was HANDOFF's line saying no reviewer or drop test had seen `docs/orientation.md` yet. So I started cold and followed the page as written. That makes this one fresh seat reading it, not a drop test.

**The main problem:** the page sends the seat to `HANDOFF.md` next, and HANDOFF disagreed with `OBJECTIVE.md` in two places:
- HANDOFF said nana-pi has no `OBJECTIVE.md`. That file has existed since 2026-11-02.
- HANDOFF said the current priority is discovery (2026-10-27, review 11-10). `OBJECTIVE.md` says it is crafting each role's context, builder first, measured by drop tests (2026-11-02, review 11-16).

A new seat therefore had two current priorities. I took `OBJECTIVE.md` as right, since it is newer and quotes your words, and rewrote both HANDOFF lines to match it.

**Everything else on the page checked out.** Every file and section it points to exists. The reviewer section is accurate: the reviewer gets the review standard, the change summary and the known bugs, and reads files at the revision under review. I checked that in `pi-review.mjs` and `claude-review.mjs`.

**Edits:**
- `docs/orientation.md`:
  - The builder line now says a `Card: fix` brief may have no Precedent section. That follows the 10-22 ruling as you changed it on 11-06.
  - The seat section now says session history is kept one file per month.
  - It also says that when HANDOFF and the file it summarises disagree, that file wins and the seat rewrites the HANDOFF line.
- `HANDOFF.md`: the two corrected lines, and the orientation line now says one fresh seat has followed the page.
- `docs/sessions/2026-11.md` (new): there was no November history file. It records this session and scores it STRETCH, because the work was on the seat's context while the priority puts the builder first.

All three files pass `nana-writing`. The two HANDOFF-related tests I ran also pass.

**What I could not do:** the sandbox blocks the network, so I read no GitHub issues or replies, including the `ask` and `next` ones. A decision you made only in an issue is not reflected in this work.

**Decision for you:** your knowledge entry 17 (11-03) says "we are pausing nana-pi development" to design na-na, and "start real runs and not fall into more machineries". HANDOFF shows nana-pi work from 11-05 to 11-07, but nothing says whether the pause ended, and the page doesn't mention it. Is the pause over? If it isn't, the page needs a line about it.

**Suggested next step:** no builder or reviewer has read the page yet. The cheapest real test is to ask the next lane's builder and reviewer to list any page line they could not act on. A real drop test of the page has to wait for the builder drop-test harness.

