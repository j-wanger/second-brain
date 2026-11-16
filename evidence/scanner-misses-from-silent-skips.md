---
name: Scanner misses came partly from silently skipped files
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Sampling 50 alerts per tool, secret scanners' false alarms came from generic keyword regexes, key headers with no body, entropy rules and commit hashes; misses came from faulty regexes, file types skipped silently and stale rule sets.

## Sources
- notes/items/arxiv-org-abs-2307-00714.md: ggshield skips HTML without saying so

## History
- 2026-11-16 b12: created from the secret-detection tools study
