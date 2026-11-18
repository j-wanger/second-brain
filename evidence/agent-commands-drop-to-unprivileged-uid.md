---
name: Drop every agent command to an unprivileged user at one chokepoint
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
  - {to: guard-fails-closed, as: technique}
---
A tool server running as root drops every agent-facing command to an unprivileged user at one chokepoint, so it cannot read grading data; if the target user is unset it raises rather than run as root; harness variables are scrubbed.

## Sources
- sources/repos/surge-ai__handbook.md: docker/packages/core/core/tools/sandbox.py, _AGENT_ENV_DROP_PREFIXES (unmeasured)

## History
- 2026-11-18 b158: created from the HANDBOOK.md repo study
