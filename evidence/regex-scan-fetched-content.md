---
name: Scan fetched web content for injection patterns, block or warn
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
After a web fetch, a hook scans the result with regexes: high-confidence injection signals such as chat-template tags and override phrases block, low-confidence ones such as role tags and long base64 blobs warn; parse errors fail open.

## Sources
- sources/repos/nirecom__agents.md: hooks/scan-inbound.js (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
