# Code and docs at the checkpoint B parent state

All files are `git show 89afbe5598bd0ded716df1fe8c57515122f4fda6:<path>` from the nana-pi repository (main, 2026-11-07 05:09 -0500). Nothing here is from a later commit.

| File here | Path in nana-pi | What it is |
|---|---|---|
| `OBJECTIVE.md` | `OBJECTIVE.md` | nana-pi objective and current priority (since 2026-11-02) |
| `HANDOFF.md` | `HANDOFF.md` | Frontier file read at session start |
| `memory-factory-design-2026-10-31.md` | `docs/memory-factory-design-2026-10-31.md` | Owner-confirmed memory factory vision, stations, principles |
| `nana-knowledge-README.md` | `packages/nana-knowledge/README.md` | Knowledge index, query, hook and pi extension contract |
| `nana-knowledge-extension.ts` | `packages/nana-knowledge/extensions/nana-knowledge.ts` | pi extension: automatic pull on `before_agent_start` |
| `nana-knowledge-hook.ts` | `packages/nana-knowledge/lib/hook.ts` | Shared pull logic (skips, top-3 BM25, dedup, log) |
| `nana-knowledge-cli.ts` | `packages/nana-knowledge/bin/nana-knowledge.ts` | `build`, `query`, `status`, `hook` CLI |
| `knowledge-uplift-2026-10-09-README.md` | `docs/reviews/knowledge-uplift-2026-10-09/README.md` | Seat measurement of pointer reads (evidence record) |
| `memory-run.mjs` | `packages/nana-pack/lib/memory-run.mjs` | Automatic making run (units, caps, merge, push) |
| `memory-start.mjs` | `packages/nana-pack/lib/memory-start.mjs` | Detached starter shared by land and SessionEnd |
| `nana-memory.mjs` | `packages/nana-pack/bin/nana-memory.mjs` | `nana-memory enable / make / status` |
| `nana-memory-end.mjs` | `packages/nana-setup/claude/hooks/nana-memory-end.mjs` | Claude Code SessionEnd hook that starts making |

Not copied but referenced in the packet: `packages/nana-pack/bin/nana-land.mjs` (36 KB; lines 34-35 import `startMemory`, lines 501-505 append the memory line to the land record, line 544 passes `startMemory` into `runLand`), `packages/nana-pack/README.md` (profile, curation and outcome sections), `docs/requirements-tree.md`, `docs/known-bugs/FEAT-0{03,04,40,41,42,43}.md`.
