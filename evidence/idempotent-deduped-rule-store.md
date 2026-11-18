---
name: "An extracted rule store that is idempotent, deduplicated and capped"
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Hash processed turns so each is extracted once, with no model call if nothing is new; merge rules at token Jaccard 0.8 or above, keeping the longer wording; cap files at 60 rules; on model failure leave the store untouched.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: scripts/triage.py; unmeasured

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study
