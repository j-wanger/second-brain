---
name: Most agent-fault PR rejections were submitted with failing checks
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
---
Of 126 rejected agent PRs labelled agentic failure, 48 read "Failing tests" and about 25 more were CI check summaries, so roughly 60% of real agent failures were red CI at submission.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: the note author's tally of the annotators' comments, not the paper's; the agents may have had no CI access

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
