---
name: Warn when a memory index passes the harness's load cap
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Warn when the agent's memory index file passes the harness's load cap, such as the first 200 lines or 25KB, because entries past the cap are silently never loaded.

## Sources
- sources/repos/YawLabs__ctxlint.md: ctxlint memory check (unmeasured)
- sources/repos/eous__turnstone-memory.md: the index is generated from each memory's one-line description, older memories sit behind hub files, and the generator warns at 180 lines or 22,000 bytes, before the loader's silent 200-line or 25KB cut

## History
- 2026-11-17 b108: created from the ctxlint repo study
- 2026-11-17 b123: Sources line from the turnstone-memory repo study
