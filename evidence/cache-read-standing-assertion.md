---
name: "A standing test asserts that a repeated request reads from cache"
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Cache regressions are silent, so keep a standing check rather than a one-time look: an integration test asserting that a second identical request shows cache-read tokens above zero, or monitoring on the usage fields.

## Sources
- sources/repos/anthropics__skills.md: prompt-caching.md: the usage fields are the only ground truth that caching works; re-check them whenever prompt-assembly code changes (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
