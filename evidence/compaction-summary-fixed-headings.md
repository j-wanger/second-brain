---
name: A compaction summary with fixed headings
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Write compaction summaries, or the handoff written at compaction, under fixed headings, such as Goal, Instructions, Progress, Relevant Artifacts, Next Steps.

## Sources
- notes/items/gh-omnara-ai-omnara.md: internal/compaction/prompts.go; unmeasured
- notes/items/gh-hkuds-nanobot.md: the consolidator always keeps a working-state handoff (objective, status, results, blockers, next action, identifiers); triggered by token pressure, idle timeout or a command; unmeasured
- notes/items/gh-parcadei-continuous-claude.md: on an automatic compact a PreCompact hook writes a handoff YAML with fixed keys goal, now, test, done_this_session, blockers, questions, decisions, worked, failed, next, files; unmeasured
- sources/repos/Arize-ai__phoenix.md: compaction forces a checkpoint tool call with fixed fields (objectives, constraints, decisions, active work, blockers, next steps, exact identifiers), updating the earlier checkpoint; history reloads from the latest one
- sources/repos/HKUDS__nanobot.md: consolidator_archive.md keeps objective, status, results, blockers, next action and exact identifiers; other facts must pass four SNIP tests
- sources/repos/JetBrains-Research__the-complexity-trap.md: summarizer tracks completed, pending, current state, code state, tests; unmeasured
- sources/repos/alibaba__open-code-review.md: review-agent compression prompt with five fixed parts (confirmed issues, tool conclusions, completed, pending, current focus), file paths only
- sources/repos/enes-alatas__spool.md: the rotation handoff request asks for work in progress and its exact state, decisions and why, and next steps; the carried note is capped at 4000 characters
- sources/repos/kenneth-ge__opencode-context-engineering.md: compaction.ts summary template Goal, Instructions, Discoveries, Accomplished, Relevant files, written for another agent to continue; the interrupted message is replayed after
- sources/repos/opendev-to__opendev.md: the compaction prompt fills a fixed template (objective, decisions, files, commands, user messages verbatim, progress, errors, next action quoting the user) under 800 words, after reasoning in analysis tags (unmeasured)

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-16 f-b60: statement widened minimally to the handoff written at compaction and to other field lists ("such as"); nanobot and Continuous Claude Sources lines moved here from the dropped compaction-keeps-working-state-handoff (verifier b60, logs 9231, 9301)
- 2026-11-17 b88: Sources line from the Phoenix repo; statement unchanged
- 2026-11-17 b94: Sources line from the nanobot repo note
- 2026-11-17 b96: Sources line from the complexity-trap repo
- 2026-11-17 b112: Sources line from the open-code-review repo study
- 2026-11-17 b123: Sources line from the spool repo study
- 2026-11-18 b135: Sources line from the opencode-context-engineering repo study; statement unchanged
- 2026-11-18 b147: Sources line added from the OpenDev repo study
- 2026-11-18 f-b148: verifier b148 (log 19842): parcadei__Continuous-Claude-v3 line moved here from compaction-keeps-working-state-handoff; compaction-keeps-working-state-handoff is dropped (f-b60 moved its lines to compaction-summary-fixed-headings), so the line revived a retired rival node; statement unchanged
- 2026-11-18 f-fix-b151: verifier fix-b151 (log 20611): No Sources line on compaction-summary-fixed-headings: its gh-parcadei-continuous-claude note line already holds the same fixed-key YAML handoff from this repository, so remove the moved line (as b148.2 said: no line anywhere); parcadei__Continuous-Claude-v3 line removed; statement unchanged
