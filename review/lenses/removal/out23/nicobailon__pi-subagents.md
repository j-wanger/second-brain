---
repo: nicobailon__pi-subagents
lens: removal
---
## Items

### finding: Dropped a 10.6k-token bundled skill that copied the reference docs for a 3k-token one pointing to guide sections; in testing, agents blocked on an `async: false` child 2 times in 39 tasks instead of 10 (the case to avoid)
file: `CHANGELOG.md`
> - The bundled `pi-subagents` skill is about a quarter of its old size: about 3k tokens per use instead of 10.6k. It keeps the common calls, the workflow and resume examples, and the rules for when and how to delegate, and points to the `guide` sections for everything else instead of copying the reference docs. In testing, agents using it blocked on a child with `async: false` 2 times in 39 tasks instead of 10. `/council` no longer loads an extra 11k-token reference.
limits: none stated (one test of 39 tasks; models and setup not given)

### instance: Dropped marking a mission completed on a background writer run's own report, because a claimed result looked like a proven one; the mission now stays waiting until acceptance and review confirm it or the user closes it (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - A mission you start with `mission` or `missionId` no longer becomes `completed` when nothing confirmed its result. Before, a background writer run with only its own report marked its mission `completed`, so a claimed result looked like a proven one. When the run, or any workflow child in the mission, ends with acceptance `review-required`, `rejected`, `claimed`, or `pending`, the mission now stays `waiting`, and `mission.show` lists each child's acceptance status.

### instance: Dropped sending view-only slash-command reports such as `/subagent-cost` into every later model request; they stay saved, shown in the TUI and sent to RPC callers, while `/run` results stay in context because the model needs them (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - `/subagent-cost` and other view-only slash reports no longer go into every later model request. They are still saved, shown in the TUI and sent to RPC callers. `/run` results stay in context because the model needs them. Reports saved before this update stay until compaction, so updating doesn't break a session's prompt cache.

### finding: Dropped streaming the full message transcript in subagent progress snapshots; a long or deeply nested fan-out exceeded the child-stdout protocol cap and got the child killed. Snapshots now carry compact tool-call summaries (the case to avoid)
file: `CHANGELOG.md`
> - Bounded streamed subagent progress snapshots so a long or deeply nested fan-out no longer emits a `tool_execution_update` line above the child-stdout protocol cap and gets the child killed with `protocol_output_limit`. Streamed `onUpdate` snapshots now carry compact tool-call summaries instead of the full message transcript, cap `recentTools`, and truncate `recentOutput` line length; the returned result and detached-exit recovery keep the full transcript.
limits: none stated
