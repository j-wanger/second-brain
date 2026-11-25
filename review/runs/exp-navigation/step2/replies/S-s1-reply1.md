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