---
name: Shrink a quiet file read only before it enters the cached prefix
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Keep a file read verbatim while its file is active; after a few quiet turns replace it with a retrieval marker, only if it is still outside the cached prefix, and replay that marker identically afterwards.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: read_maturation.py; the file stays on disk, so a confused model re-reads at one tool call; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
