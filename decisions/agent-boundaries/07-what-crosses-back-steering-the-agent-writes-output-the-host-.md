---
id: agent-boundaries/7
theme: agent-boundaries
question: 'What crosses back: steering the agent writes, output the host applies'
status: proposed
ideas:
- agent-output-is-hostile-at-copy-out
- agent-writable-state-is-attack-surface
- govern-agent-config-like-ci
- human-authors-agent-commits
- record-actor-of-every-action
---
**Default:** every path that writes state the agent later loads is attack surface, including compaction summaries and skill creation [[agent-writable-state-is-attack-surface]]. Deny agent writes to a fixed list of steering files [[always-protected-write-paths]], and govern agent config like packages and CI [[govern-agent-config-like-ci]] [[agent-config-files-rarely-maintained]]; what memory admits, including at recall, is agent memory's decision [[write-provenance-gate]] [[admit-recalled-note-by-recompute-or-sealed-reference]]. When the host copies or applies sandbox output, treat it all as hostile: paths, symlinks, git metadata and names that can change between check and use [[agent-output-is-hostile-at-copy-out]]. Record the actor kind on every action [[record-actor-of-every-action]], the person running the agent as commit author [[human-authors-agent-commits]].
**Why:** one poisoned write acts in later sessions, and careless copy-out lets the agent reach past its sandbox.
**Changes when:** the written state runs as code, such as a skill with scripts: text defenses do not reach it [[agent-writable-state-is-attack-surface]], so only a block on the write itself holds.

## History
- 2026-11-23: extracted verbatim from themes/agent-boundaries.md section 7; ideas placed by the principles dry run (review/principles/)
