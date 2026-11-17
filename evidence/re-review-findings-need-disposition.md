---
name: On re-review, every earlier finding gets a disposition, withdrawn included
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
On a re-review, list paths changed and unchanged since the last audit, and require each earlier finding to be marked fixed, not fixed, superseded or withdrawn, so a wrong finding on unchanged code cannot block forever.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: reviewer_prompts.py; one code comment records retry rounds falling from 94k to 36k to 29k tokens

## History
- 2026-11-16 b47: created from the reviewer-agent study
