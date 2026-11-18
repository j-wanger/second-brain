---
name: Sandbox defaults scope writes by isolation level and deny credential reads
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Build the sandbox's write allowlist from an isolation level (strict allows only the session directory), always allow the agents' own state directories, deny reads of ~/.ssh, ~/.aws and ~/.gnupg and writes to .env by default.

## Sources
- sources/repos/slopus__happy.md: docs/plans/sandbox-runtime.md and packages/happy-cli/src/sandbox/config.ts; /tmp is an extra write path by default; unmeasured

## History
- 2026-11-18 b156: created from the Happy repo study
