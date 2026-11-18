---
name: "Post only high-severity findings as inline threads"
kind: technique
attached_to:
  - {to: more-findings-dilute-each, as: technique}
---
A model reviewer re-reviews on every push, posts findings of severity 3 or higher as inline threads and keeps every finding in the summary; it approves automatically when it has no suggestions or review effort is at most 2.

## Sources
- sources/repos/pnpm__pnpm.md: .pr_agent.toml inline_comments_severity_threshold = 3 and auto_approve_for_low_review_effort = 2; unmeasured

## History
- 2026-11-18 b149: created from the pnpm repo study
