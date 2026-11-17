---
name: A sub-agent declares by flags what it inherits from its parent
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Each sub-agent declares by flags what it inherits from its parent's context: open files, dialogue, event bus, folders. By default it gets the folders and open files, not the dialogue; a sub-agent's exploration reaches the parent only as its result.

## Sources
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: SICA's InheritanceFlags and README (unmeasured)

## History
- 2026-11-17 b99: created from the SICA repo study
- 2026-11-17 f-b99: statement end reworded (verifier b99, log 14351): the result-only return comes from the sub-agent boundary, not the default flags
