---
status: dropped
dropped_why: "verifier b172 (log 21271, unfixed); blind recheck upheld: the union of children's privileges is the case to avoid on delegation-never-raises-authority, not a technique carrying it out"
name: Nested delegation is off by default, allowlisted and depth-capped
kind: technique
attached_to: []
---
Keep nested delegation off by default, allow only listed child agents, and cap depth at 2, where an agent gets no nested tools. A child runs with its own tools, so delegating grants their union.

## Sources
- sources/repos/tintinweb__pi-subagents.md: src/nested-tools.ts, src/agent-runner.ts and README.md; the parent's restrictions are not inherited, so the allowlist is the privilege boundary (unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
- 2026-11-19 f-owner: owner ruling 2026-11-19 (case-to-avoid lines do not count toward the word cap): detached from delegation-never-raises-authority and dropped (verifier b172, log 21271 unfixed; blind recheck exp-verifier-lens-cross-family, b160 log 21174); recorded there as a case-to-avoid Implementations line
