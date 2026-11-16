---
name: Flag hacks with command regexes, then have a model confirm
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Detect hacking apart from preventing it: regex rules over trajectory commands (read a secret file, download the solution) flag candidates, and a model confirms each flag.

## Sources
- notes/items/arxiv-org-abs-2609-08149.md: analyzers/hack_detection; the note judges rules like mock|Mock and rm -rf noisy on honest work

## History
- 2026-11-16 b18: created from SWE-Bench Pro Verified
