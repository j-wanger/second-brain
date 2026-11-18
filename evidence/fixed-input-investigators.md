---
name: Investigator subagents get a fixed minimal input, never the thread
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
  - {to: fan-out-only-for-separable-work, as: technique}
---
Give each parallel investigator subagent only fixed inputs (symptom, onset window, one source binding, its first-check queries), so a poisoned thread cannot steer it; each returns a fixed checked/found/not-found shape, and fan-out is reserved for pages.

## Sources
- sources/repos/anthropics__oncall-kit.md: skills/triage/SKILL.md: exactly four inputs per investigator, a fixed CHECKED/FOUND/NOT FOUND/CANNOT ACCESS return, synthesis by the caller alone; fan-out multiplies token cost, so never for a morning-log item

## History
- 2026-11-17 b114: created from the oncall-kit repo study
