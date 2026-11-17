---
name: Tell prose from random strings by characters per token
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
To cut false alarms on candidate secrets, count characters per cl100k BPE token: a ratio of 2.5 or more, or a five-letter dictionary word, marks the string as prose, not random.

## Sources
- notes/items/gh-betterleaks-betterleaks.md: Betterleaks failsTokenEfficiency filter; its use as a false-alarm filter elsewhere is untested

## History
- 2026-11-16 b64: created from the Betterleaks code study
