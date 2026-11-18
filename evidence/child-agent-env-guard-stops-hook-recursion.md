---
name: "An environment flag stops a hook's child agent from re-firing the hook"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When a hook spawns a child agent whose own session-end hook would run the same script again, set an environment variable in the child and have the script exit at once when it is set.

## Sources
- sources/repos/searchsim-org__knowledge-triage-skill.md: hooks/extract-rules.sh; unmeasured

## History
- 2026-11-18 b154: created from the knowledge-triage skill repo study
