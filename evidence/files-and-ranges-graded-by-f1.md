---
name: Grade retrieval output as files and line ranges by weighted F1
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Have retrieval return files with line ranges, score them against labels by weighted F1 averaged over files and over lines, give malformed calls or answers zero reward, and drop any separate format reward.

## Sources
- notes/items/cognition-com-blog-swe-grep.md: the RL reward; the eval metric is F-beta with beta 0.5

## History
- 2026-11-17 b81: created from Cognition's SWE-grep post
