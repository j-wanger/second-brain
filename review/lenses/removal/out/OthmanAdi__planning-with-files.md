---
repo: OthmanAdi__planning-with-files
lens: removal
---
## Items

### finding: Dropped a Stop hook that blocked stopping while plan phases were pending, plus imperative "continue working" wording; it pushed the agent into the next phase unasked. Replaced by an advisory progress-sync message (the case to avoid)
file: `CHANGELOG.md`
> `.codex/hooks/stop.py` previously emitted `{"decision": "block"}` on the first stop while phases were still pending and `stop_hook_active` was false, which pushed the Codex agent to continue into the next phase without the user asking. The conditional block path is removed: the adapter now emits a single advisory `systemMessage`, and `.codex/hooks/stop.sh` drops the imperative "continue working on the remaining phases" wording in favor of a plain progress-sync reminder. This matches the v3 design principle that an incomplete plan alone never blocks a stop.
limits: none stated (Codex adapter only; one reported issue, #178)
