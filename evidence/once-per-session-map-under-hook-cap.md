---
name: Inject a codebase map once per session, cut below the hook cap
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
A session-start or prompt hook injects a project map as added context, records a per-session flag so it is not repeated, and truncates it to 9000 characters, leaving room under the host's 10000-character hook output limit for other hooks.

## Sources
- sources/repos/carlrannaberg__claudekit.md: cli/hooks/codebase-map.ts and constants.ts; unmeasured

## History
- 2026-11-17 b117: created from the claudekit repo study
