---
name: Prefix child output that looks like a result line
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
One runner owns the result lines; any child output line shaped like a result line gets a neutralizing prefix, so a test or tool cannot forge a verdict.

## Sources
- notes/items/gh-nirecom-agents.md: the run-all neutralized prefix in the test-result contract

## History
- 2026-11-16 b37: created from nirecom agents
