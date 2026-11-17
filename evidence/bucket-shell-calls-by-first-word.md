---
name: Bucket agent shell calls by the command's first word
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Classify each shell tool call by the first non-comment word of its command into file, build, network, git and grep buckets, so shell use can be compared with the dedicated tools.

## Sources
- sources/repos/SALT-NLP__SWE-chat.md: swechat.py _first_word and the bucket rules; unmeasured

## History
- 2026-11-17 b103: created from the SWE-chat repo study
