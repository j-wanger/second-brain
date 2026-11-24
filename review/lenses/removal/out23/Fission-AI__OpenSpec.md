---
repo: Fission-AI__OpenSpec
lens: removal
---
## Items

### finding: Dropped a skill handing spec sync to a background task and archiving immediately; the archive moved specs out from under the sync, specs were never updated, yet the summary said synced. Sync now runs inline, checked first (the case to avoid)
file: `CHANGELOG.md`
> the generated `openspec-archive-change` skill (and the matching `opsx:archive` command) handed the spec sync to a background task and then moved the change folder immediately. The archive could move the delta specs out from under the running sync: the change ended up archived, `openspec/specs/` was never updated, and the summary still reported `Specs: ✓ Synced`. The sync now runs inline, and the archive only proceeds once every capability with a delta spec has been checked against it
limits: none stated

### finding: Dropped embedding one-line "common artifact patterns" in a skill prompt; agents followed those shortcuts instead of a custom schema's instruction field whenever artifact names looked familiar. The instruction field is now stated as authoritative (the case to avoid)
file: `CHANGELOG.md`
> **Custom schema instructions are no longer overridden by hard-coded spec-driven patterns** — the `openspec-continue-change` skill/command embedded one-line "common artifact patterns" for proposal.md, specs, design.md, and tasks.md, so agents followed those shortcuts instead of the schema's `instruction` field whenever a custom schema reused familiar artifact names. The templates now state that the `instruction` field is the authoritative guidance
limits: none stated (one issue, #777)

### instance: Dropped instructing the agent to plan all capability spec files before writing any; a large change sat silent until all were planned and an interrupted run lost everything. Each file is now written as soon as drafted (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> The specs instruction now tells the agent to write each capability's spec file as soon as it has drafted it, announcing each one first, instead of planning all of them before writing any. A change with many capabilities no longer sits silent until every file is planned, and an interrupted run keeps the files it already wrote.
