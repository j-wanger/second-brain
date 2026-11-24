---
repo: gastownhall__gastown
lens: coverage
---
## Items

### technique: Gas Town's scheduler caps concurrent polecats (max_polecats) and counts every polecat, scheduled or slung directly, because API rate limits, memory and CPU are shared; its docs say direct dispatch for convoys under 5 issues, the cap for 5+
file: `docs/design/scheduler.md`
> Without the scheduler, slinging N beads spawns N polecats simultaneously, exhausting API rate limits, memory, and CPU. The scheduler introduces a governor: beads enter a waiting state and the daemon dispatches them incrementally, respecting a configurable concurrency cap.
file: `docs/design/scheduler.md`
> ### Active Polecat Counting
>
> Active polecats are counted by scanning tmux sessions and matching role via `session.ParseSessionName()`. This counts **all** polecats (both scheduler-dispatched and directly-slung) because API rate limits, memory, and CPU are shared resources.
file: `docs/design/scheduler.md`
> ### When to Use Which
>
> - **Small convoys (< 5 issues)**: Direct dispatch (default, max_polecats=-1)
> - **Large batches (5+ issues)**: Set `scheduler.max_polecats` for capacity-controlled dispatch
decision: harness-engineering/8 (condition): Sets the cap at shared constraints (rate limits, memory, CPU), counted across all dispatch paths, and states a batch size below which no cap is used.
