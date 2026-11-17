---
name: Pin the reproduction tests' digests when assigning a repair
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Store the digests of the reproduction tests in the repair assignment; accept completion only at the exact commit, on an unchanged base, with a clean tree and unmodified tests, then have the host rerun the tests itself.

## Sources
- sources/repos/Tencent__SkillHone.md: execution.ts and docs/deepseek-harness.md; a repair role never approves its own merge; unmeasured

## History
- 2026-11-17 b106: created from the SkillHone repo study
