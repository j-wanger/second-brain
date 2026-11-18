---
name: A command allowlist is guidance; the sandbox is the containment
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Treat an agent's command allowlist as guidance, not containment, since a broad entry admits arbitrary execution; contain the agent with a sandbox, network allowlist and no write token, and route writes through declared safe outputs capped per run.

## Sources
- sources/repos/langfuse__langfuse.md: .github/workflows/dependabot-security-maintainer.md; pnpm:* also admits pnpm exec, untrusted alert feeds are pre-fetched read-only, at most 10 pull requests (unmeasured)

## History
- 2026-11-18 b138: created from the langfuse repo study
