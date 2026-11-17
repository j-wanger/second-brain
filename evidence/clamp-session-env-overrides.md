---
name: Strip environment overrides that re-grant permissions or redirect endpoints
kind: technique
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: technique}
---
Strip from a non-privileged user's session environment overrides any key that re-grants permissions or redirects an endpoint, since a base-URL override sends the operator's API key to a host the user chooses.

## Sources
- sources/repos/Ark0N__Codeman.md: src/session-env-clamp.ts; the user's own API key stays overridable, as it removes privilege (unmeasured)

## History
- 2026-11-17 b88: created from the Codeman repo
