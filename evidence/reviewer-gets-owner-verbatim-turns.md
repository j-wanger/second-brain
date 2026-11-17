---
name: The reviewer reads the owner's own words
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
Lift the person's verbatim typed turns from the transcript and pass them into every reviewer prompt as operator context, so review is judged against what the owner asked.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: operator context in reviewer_prompts.py; unmeasured

## History
- 2026-11-16 b47: created from the reviewer-agent study
