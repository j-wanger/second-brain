---
name: A hosted runner's layout is not a stable contract
aliases: [runner image changes, probe with fallback]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: pass-on-one-platform-not-another, type: overlaps, why: "shared: the environment a check runs on shapes its result; differs: that one is two platforms differing, this one is one hosted platform changing under the harness"}
---
A hosted runner's layout, such as a drive or path, can be removed and later restored by its provider. Probe for it at run time and keep a fallback rather than assuming it.

## Implementations
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: a hosted runner image is a platform that changes: GitHub removed the D: drive from one Windows image and restored it a month later; the script probes for it at run time with a fallback

## History
- 2026-11-17 f-b77: created (verifier b77, log 11842): b77's store_gap said no idea covers a hosted environment's layout changing under a harness, which makes the outcome new; uv line moved here from pass-on-one-platform-not-another
