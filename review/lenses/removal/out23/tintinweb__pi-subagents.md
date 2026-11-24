---
repo: tintinweb__pi-subagents
lens: removal
---
## Items

### instance: Dropped asking the model not to request worktree isolation on large repos; a repo setting now removes the parameter and its prose from the tool schema, since leftover prose teaches the model to pass an undeclared parameter (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> On a repo large enough that every worktree costs real time and disk, the only defence was asking the model not to request one. Set `"worktreeIsolation": false` in `subagents.json` (or `/agents → Settings → Worktree isolation`) and the `Agent` tool's `isolation` parameter is dropped from the schema entirely, along with the usage-note bullet describing it and the `/agents` generator's frontmatter field — the same trade `schedule` already makes when scheduling is disabled, and necessary, since prose left behind teaches the model to pass a parameter that is no longer declared and to report a branch that was never created.
