---
name: CI and the developer invoke the same named gate
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Define the pre-merge checks once as a named gate, and have CI and the developer or builder both invoke that gate, so local checks and CI cannot drift apart.

## Sources
- notes/items/gh-max-sixty-worktrunk.md: CI runs the pre-merge hook from .config/wt.toml; unmeasured
- notes/items/blog-exe-dev-replace-your-ci.md: the agent gets a command that runs the merge-queue checks without merging, calling the gate's own check list rather than a copy, so it sees a failure while its context is alive (unmeasured)
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: the follow-up repeats Crawshaw's rule: give agents the same command the merge gate runs, minus the merge

## History
- 2026-11-16 b37: created from worktrunk
- 2026-11-16 b64: Sources line from the exe.dev merge-queue post
- 2026-11-16 b64: Sources line from Danjou's CI-for-agents post
