---
name: An unattended fixer leaves a patch; a separate job publishes
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
An unattended triage agent must reproduce the issue as a test and leave a patch file and PR body in an output folder; a separate publish job opens the draft PR, so the agent never pushes.

## Sources
- notes/items/gh-microsoft-playwright-cli.md: .claude/skills/playwright-triage/SKILL.md in a GitHub Action

## History
- 2026-11-17 b81: created from microsoft/playwright-cli
