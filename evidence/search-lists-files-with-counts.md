---
name: Search returns files with match counts and refuses broad queries
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Have search tools list matching files with match counts rather than the matching lines, and refuse above a cap with a message to narrow the search.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: cap is 50 in the paper and 100 in the code
- sources/repos/SWE-agent__SWE-agent.md: tools/search/bin/search_dir lists files with match counts and refuses above 100 files

## History
- 2026-11-16 b49: created from SWE-agent
- 2026-11-17 b104: Sources line from the SWE-agent repo study
