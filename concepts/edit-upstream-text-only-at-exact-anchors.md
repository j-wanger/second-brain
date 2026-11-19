---
name: Edit text another component owns only at exact anchors
aliases: [anchor or leave intact, surgical prompt edit]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: agent-changes-what-steers-it, role: primary}
relations: []
---
When code edits text that another component owns and may reword, such as a harness's system prompt, locate each cut by exact wording. If the wording is not found, leave the text intact and report it rather than guess.

## Implementations
- sources/repos/ZiChuanLan__pi-purge.md: a prompt-editing extension cuts harness prompt sections by exact wording and, on a miss, leaves the prompt intact and reports the section as not matched, through the technique anchor-or-leave-intact (unmeasured)
- sources/repos/voidzero-dev__vite-plus.md: the CLI rewrites only the marker-delimited section of a user's agent instruction file when outdated; with no markers or no file it writes nothing and never creates one (unmeasured)

## History
- 2026-11-17 f-b109: created (verifier b109, log 15558): the b109 store_gap said no idea covers editing text owned by an upstream tool whose wording can change, so the outcome is new; anchor-or-leave-intact moved here from guard-fails-closed
- 2026-11-18 b162: refined with the Vite+ repo study; statement unchanged
