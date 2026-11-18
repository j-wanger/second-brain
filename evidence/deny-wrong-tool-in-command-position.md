---
name: Deny a wrong tool only where it stands in command position
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A pre-tool hook denies shell commands that invoke a forbidden tool in command position (at the start, after a separator, subshell or variable assignment), not inside quoted arguments, and the denial names the project's tool to use instead.

## Sources
- sources/repos/renovatebot__renovate.md: pretooluse-check.ts denies npm, npx and yarn with "Use pnpm instead" (unmeasured)

## History
- 2026-11-18 b152: created from the Renovate repo study
