---
name: Hash the early prefix per session to log cache-busting drift
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Per session, hash the canonicalized system prompt, tools and first 3 messages; growth into that window is benign, while a settled early message that changes or disappears is logged as drift. The request is never changed.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: drift_detector.rs; cache markers stripped before hashing; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
