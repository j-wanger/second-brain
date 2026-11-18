---
name: The reviewer reads the owner's own words
kind: technique
attached_to:
  - {to: review-checks-correctness-not-need, as: technique}
---
Lift the person's verbatim typed turns from the transcript and pass them into every reviewer prompt as operator context, so review is judged against what the owner asked.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: operator context in reviewer_prompts.py; unmeasured
- sources/repos/rladr-org__reviewer-agent.md: human-origin transcript entries relayed into each reviewer prompt, clipped oldest-first; added after the reviewer could not see an operator's authorization; unmeasured

## History
- 2026-11-16 b47: created from the reviewer-agent study
- 2026-11-18 b153: Sources line from the second reviewer-agent repo study; statement unchanged
