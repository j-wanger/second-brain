---
name: A change's own verified defects are never deferred
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When routing review findings to patch, decide or defer, defer only pre-existing problems, unverified claims and fixes to agent-context files; a verified defect the change itself caused is never deferred.

## Sources
- notes/items/gh-bmad-code-org-bmad-method.md: BMAD-METHOD step-04-route.md; prompt text only, nothing enforces it
- notes/items/gh-google-eng-practices.md: Google's guide: new complexity a change introduces is fixed before submit; problems it only exposes get a filed bug, since later cleanup usually never happens

## History
- 2026-11-16 b45: created from BMAD-METHOD
- 2026-11-16 b45: Sources line from Google's code review guide
