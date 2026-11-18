---
name: "All 19 red tests on a branch were already red on base"
kind: finding
attached_to:
  - {to: tell-agent-pre-existing-failures, as: evidence+}
---
A branch under review showed 19 red tests; the same 19 were red on the base branch on the same host, so reported as findings they would be zero signal. Running the base in the same environment exposed this.

## Sources
- sources/repos/saphan-ai__proven.md: Proven hackathon/planning/answers/master-saphan-agent-onion.md; a single case, reported by one agent

## History
- 2026-11-18 b154: created from the Proven repo study
