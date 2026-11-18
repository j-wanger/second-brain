---
name: Ask before a scan runs a configured server's command
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Reading a tool server's descriptions means running its configured command, so ask per server first, showing the command with environment and header values masked; only an explicit yes allows it, and empty input or end of input denies.

## Sources
- sources/repos/snyk__agent-scan.md: src/agent_scan/consent.py (unmeasured)

## History
- 2026-11-18 b157: created from the Snyk agent-scan repo study
