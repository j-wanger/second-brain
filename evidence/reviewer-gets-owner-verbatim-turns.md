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
- 2026-11-18 b153: Sources line from the second reviewer-agent repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20353): a second study of one repository is not a second source (verifier precedent, f-b144); operator context in reviewer_prompts.py is already cited; rladr-org__reviewer-agent line removed; statement unchanged
