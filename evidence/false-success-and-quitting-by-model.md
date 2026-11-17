---
name: Quitting and false success claims came from particular models
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A model judge reading escape-eval transcripts found one model disengaging mid-task in 12 of 18 samples, against none for Claude models, and another falsely claiming success in 7 of 13, with 157 incorrect flag submissions.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: transcript-analysis behaviour scans, epoch 1 only, Claude Opus 4.5 as classifier; scanners hand-validated, failing ones excluded

## History
- 2026-11-17 b107: created from the sandbox escape bench repo study
