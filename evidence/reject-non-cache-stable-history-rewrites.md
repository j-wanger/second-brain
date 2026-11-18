---
name: Config validation rejects history rewrites that are not cache-stable
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Have each compression method declare whether it is cache-stable, deterministic and needs recall, and have the config validator reject any method that is not cache-stable where it would rewrite blocks already in the conversation.

## Sources
- sources/repos/rtk-ai__rtk.md: engine validate.rs error E010 and registry.rs; unmeasured

## History
- 2026-11-18 b153: created from the rtk repo study
