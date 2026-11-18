---
name: Refuse to resume when evolved tools or prompts changed since the checkpoint
status: dropped
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Checkpoint a long self-improvement run per committed task and fingerprint the committed tools, prompts, model and method settings; refuse to resume if any changed since the checkpoint.

## Sources
- sources/repos/theseus-labs-rsi__SelfImprove-Bench.md: rsi_methods/AHE/AHEAdaptor.py and benchmark/RESUME.md (unmeasured)

## History
- 2026-11-18 b159: created from the SelfImprove-Bench repo study
- 2026-11-18 f-b159: dropped (verifier b159, log 21205): all-or-nothing-resume-identity already states the technique (reject the whole resume when any bound input, model or provider changed); the SelfImprove-Bench line moved there as a Sources line
