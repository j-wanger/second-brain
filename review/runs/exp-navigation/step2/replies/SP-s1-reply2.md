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