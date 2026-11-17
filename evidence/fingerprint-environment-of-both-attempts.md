---
name: Fingerprint both attempts' environment before calling a rerun a flake
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a failed CI attempt goes green on rerun, grep action SHAs, runner image version and runtime version from both attempts' logs; a match makes it a true rerun on those axes, a difference means the green proves less.

## Sources
- notes/items/github-blog-changelog-2026-10-14-github-actions-workflow-lockfiles-in-public-pre.md: applied to 2 real red-then-green reruns at one commit; in 2 of 2 every action SHA, the runner image version and the node version matched

## History
- 2026-11-16 b66: created from the workflow-lockfiles study
