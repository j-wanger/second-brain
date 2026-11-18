---
name: Redirect web fetches of repository URLs to the hosting CLI
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-tool hook catches web fetches of GitHub URLs, including batched URLs, and redirects the agent to the gh CLI or a shallow clone; it reads only URL fields, so a prompt merely mentioning GitHub is not denied.

## Sources
- sources/repos/trailofbits__skills.md: plugins/gh-cli/hooks/intercept-github-fetch.sh (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
