---
name: Failed runs often reached the right file
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Failed coding-agent runs touched the gold file 59-81% of the time, against 92-97% for successful runs; only about 27% of successful patches touched the gold function and 3-8% matched the exact hunks.

## Sources
- notes/items/arxiv-org-abs-2511-00197.md: three agents on SWE-bench Lite and Verified, Table 5

## History
- 2026-11-17 b74: created from the trajectory study (2511.00197)
