---
name: Independent verifier runs caught 18 to 20 of 20 planted errors
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Four independent verifier runs each caught 18 to 20 of 20 errors planted in one ingest batch's decisions (mean 0.975), against a flag rate of 0.243 on 76 unplanted lines. The plants were easier than natural errors.

## Sources
- sources/runs/exp-verifier-one-vs-two.md: own run, preregistered; one batch, one planting agent, one model for planting and verifying

## History
- 2026-11-18 b166: created from own run exp-verifier-one-vs-two
