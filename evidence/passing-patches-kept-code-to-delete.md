---
name: Passing patches found the file but kept the line a fix should delete
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
On 197 SWE-bench Verified tasks all five submissions solved, deletion recall was 65.2 to 71.7%: models touched the right file for over 92% of targets but removed the exact line in only 44.6 to 51.6%.

## Sources
- notes/items/arxiv-org-abs-2607-28887.md: To Add Is Machine, To Delete Is Human, section 2; five submissions on one scaffold; moved lines excluded
- notes/items/arxiv-org-abs-2607-28887.md: Guard-and-Go (old logic kept behind a new condition) was 29.0% of passing patches, labelled by an LLM classifier forced to quote diff lines over 2,358 patches

## History
- 2026-11-16 b33: created from To Add Is Machine, To Delete Is Human
- 2026-11-16 b33: Guard-and-Go share logged as a second item from the same paper
