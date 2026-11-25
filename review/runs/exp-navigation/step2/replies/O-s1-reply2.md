Builders and reviewers now get the orientation too, with a section for each role. Claude Code builders and reviewers load all of it automatically. pi builders and reviewers only get a pointer telling them to read it.

**How each one gets it**
- **Claude Code builders and reviewers:** they already load the reviewed tree's own `CLAUDE.md` (R-3219). That file now imports `ORIENTATION.md`, so they get the whole file at start with no launcher change.
- **pi builders and reviewers:** pi loads only `AGENTS.md`, never `CLAUDE.md`. They get the pointer at the start of the Startup line, which now reads "Every session, seat, builder or reviewer, starts with `ORIENTATION.md`…". They read it only if they follow that line.

**What changed in `ORIENTATION.md`** (now about 420 words)
- **New "Which part is yours" section:** for a builder, the brief and the builder preamble win over this file; for a reviewer, the brief and the review standard do. The rulings are background for both, as `nana-rulings.md` itself says.
- **New Who column in the table:**
  - *all:* objective, rulings, `AGENTS.md`, requirement rows and feature map, known bugs, lane folders (the "why is the code like this" row), desk contract.
  - *seat:* `HANDOFF.md`, the `next`/`ask` issues, the seat guide, `nana-knowledge query`.

  That keeps builders away from things their preamble forbids them to touch.
- **Conflict rule:** when two sources disagree, the seat names both to you; a builder or reviewer names both in its report.

**Pickup:** I added a dated "Orientation" line under Where things stand in `HANDOFF.md`. It says the file exists, `CLAUDE.md` imports it, and nothing is committed, reviewed or pinned by a test. This checkout has no git, so nothing is committed.

**Checks:** `nana-writing` passes on `ORIENTATION.md` and `HANDOFF.md`, `nana-frontier` finds nothing, and the `templates-render` (including R-681) and `frontier` tests pass.

**Pushback:** this cuts against your current priority. `OBJECTIVE.md` says builder context is shaped one kind at a time and measured by drop tests. I've just added about 0.6k tokens to every Claude Code builder and reviewer with nothing measuring it. HANDOFF also says Claude Code launches log no context files, so the load log won't show the addition.

**Decision for you:**
- Keep it and register "orientation" as one kind in the drop-test harness, or
- Hold it to the seat by taking the import out of `CLAUDE.md` until a drop test says builders need it.

Making pi builders and reviewers get the file automatically would mean changing `pi-worker` and `pi-review`. `pi-review` is a gate-class file, so that would be a full install, hook or gate lane, and I didn't start one.