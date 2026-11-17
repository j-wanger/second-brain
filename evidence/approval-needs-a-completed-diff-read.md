---
name: An approval without a completed read of the diff is a rejection
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Read the reviewer's event stream; turn APPROVED into REJECTED when it shows no completed, untruncated, error-free read of the staged diff. A missing tool raises no error, so silence must not count as consent.

## Sources
- notes/items/gh-rladr-org-reviewer-agent.md: reviewer_backends.py parse_pi_tool_flags; over 750 audits some approvals showed no staged read (count not given)

## History
- 2026-11-16 b47: created from the reviewer-agent study
