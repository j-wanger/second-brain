---
name: Three refutation-lens verifiers vote; code counts the votes
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Give each candidate finding three verifier agents, one per refutation lens (reachability, impact, defenses), told to default to false positive; code keeps it on at least 2 of 3 true-positive votes, high confidence only if unanimous.

## Sources
- sources/repos/anthropics__claude-plugins-official.md: claude-security plugin, scan-verifier.md and finding.py; unmeasured

## History
- 2026-11-17 b113: created from the official Claude Code plugins repository
