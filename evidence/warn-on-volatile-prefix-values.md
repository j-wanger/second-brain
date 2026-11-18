---
name: Warn, without rewriting, on per-request values in the cached prefix
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Scan each request for values that change per request, such as ISO-8601 timestamps, UUIDs and request or trace IDs, inside the cached prefix, and warn without rewriting, capped at 10 findings per request.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: volatile_detector.rs; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
