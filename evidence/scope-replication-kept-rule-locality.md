---
name: "Scope replication kept rules with the content they govern"
kind: finding
attached_to:
  - {to: type-memory-by-distortion-tolerance, as: evidence+}
---
Token chunking separated a rule from content it governs in 93% of configurations; copying each constraint into every partition in its scope reached 0% at about 14.5% mean token overhead.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: references/operators.md, citing the paper's corpora; median overhead 0% since most configurations have no global-scope rule; not reproduced in this repo

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study
