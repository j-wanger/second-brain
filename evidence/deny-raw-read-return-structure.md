---
name: Deny a raw read or search and answer with structure in the denial
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A pre-tool hook denies a whole-file read of a code file of 3000 bytes or more and returns its syntax-tree and call-graph summary in the denial reason; a search hook likewise denies grep and returns semantic hits in the denial.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: tldr-read-enforcer.ts; reads with an offset or under 100 lines pass (unmeasured)
- sources/repos/parcadei__Continuous-Claude-v3.md: smart-search-router.ts applies the same move to search: every grep call is denied, literal and structural patterns are redirected, and semantic ones are run with hits returned in the denial reason

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
- 2026-11-18 b148: Sources line for the search-interception hook in the same repo
- 2026-11-18 f-b148: verifier b148 (log 19825): statement widened to the search interception its second Sources line cites; the read exemptions (offset, under 100 lines) stay on the first Sources line
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tool denial text carries structure designed for the agent
