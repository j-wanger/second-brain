---
name: Give an instance generator a sanitized seed summary and a blacklist
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
When a model generates eval instances from a real seed, give it only a whitelisted summary with no file paths or code, plus a blacklist of instances already made from that seed, and forbid reading earlier run outputs.

## Sources
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: SAFE_SEED_SUMMARY_KEYS and the seed-level task prompt; the aim is to prevent copying and near-duplicates; the contamination fit is inferred

## History
- 2026-11-17 b91: created from the SWE-Gate repository
