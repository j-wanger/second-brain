---
repo: sarkar-dipankar__grite-corpus
url: https://github.com/sarkar-dipankar/grite-corpus
commit: c5c922c3bbab438b0f96f6697903815b8324a07d
studied: 2026-11-16
files_read: [README.md, MANIFEST.toml, data/SCHEMA.md, data/DATASHEET.md, data/coordination-log.csv, mine/README.md, mine/run.py, mine/detectors/conflicting_edits.py, mine/detectors/lock_starvation.py, mine/detectors/redundant_rediscovery.py]
---
Dataset and detector scripts for a paper on mining multi-agent coding coordination from an append-only log of task claims, locks, edits and dependencies. The committed data is a 1,400-row synthetic simulation; the real agent-run dataset is not released and the repo reports no results.

## Items

### 1. idea: PR-level telemetry cannot see how concurrent coding agents coordinate; record the pre-PR process (claims, locks, edits, dependencies) as an append-only event log so coordination failures can be mined.
file: `README.md`
> Autonomous coding agents now open millions of pull requests, yet PR-level
> telemetry cannot see *how* concurrent agents coordinate before the PR. This
> corpus captures that pre-PR process — task claims, locks, edits, dependencies —
file: `data/DATASHEET.md`
> - **Purpose.** Capture the *pre-PR* multi-agent coordination process (task claims, locks,
>   edits, dependencies) that PR-outcome datasets such as AIDev cannot observe.

### 2. technique: Count multi-agent failure modes per coordination arm from the event log: last-writer-wins overwrites by another actor, denied lock claims plus longest per-actor denial run, and completions of already-completed tasks.
file: `mine/detectors/conflicting_edits.py`
> Signal: an `issue_updated` event flagged `conflict == 1`. The flag is produced by grite's real
> CRDT instrumentation (`IssueProjection::apply_tracked`): a different actor's write overwrote the
> value this event targeted. Counts silently-resolved disagreements over the same task field.
file: `mine/detectors/lock_starvation.py`
> def max_consecutive_denials(rows):
>     """Longest run of consecutive denials by a single actor (a convoy proxy), per arm."""
file: `mine/detectors/redundant_rediscovery.py`
> Signal: a `state_changed` (task completion) event flagged `duplicate == 1`, i.e. the task had
> already been completed by another agent. Without shared coordination state, agents re-do work
> that a teammate already finished.
file: `mine/run.py`
> DETECTORS = [
>     ("Conflicting edits", conflicting_edits, True),
>     ("Redundant rediscovery", redundant_rediscovery, False),
>     ("Lock starvation", lock_starvation, True),
> ]

### 3. instance: Detector definitions are pre-registered before measurement to avoid p-hacking, compared across coordination arms (none, locks only, locks plus shared state) and 2 to 64 agents; but the code implements only half of the documented detectors, and its redundant-rediscovery rule differs from the documented one (unmeasured).
file: `mine/README.md`
> **Detectors are pre-registered** — their definitions are fixed here before measurement to
> avoid p-hacking. Each maps to a row of Table~\ref{tab:taxonomy} in the paper.
file: `mine/README.md`
> | Redundant rediscovery | `detectors/redundant_rediscovery.py` | near-duplicate `memory`-labeled issue bodies created by distinct actors |
file: `MANIFEST.toml`
> agent_counts = [2, 4, 8, 16, 32, 64]
> coordination_arms = ["no-coord", "locks-only", "locks-plus-state"]
