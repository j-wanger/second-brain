---
name: Search returns files with match counts and refuses broad queries
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Have search tools list matching files with match counts rather than the matching lines, and refuse above a cap with a message to narrow the search.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: cap is 50 in the paper and 100 in the code

## History
- 2026-11-16 b49: created from SWE-agent
