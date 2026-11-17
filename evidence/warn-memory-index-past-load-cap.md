---
name: Warn when a memory index passes the harness's load cap
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Warn when the agent's memory index file passes the harness's load cap, such as the first 200 lines or 25KB, because entries past the cap are silently never loaded.

## Sources
- sources/repos/YawLabs__ctxlint.md: ctxlint memory check (unmeasured)

## History
- 2026-11-17 b108: created from the ctxlint repo study
