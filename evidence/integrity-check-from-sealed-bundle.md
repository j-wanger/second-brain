---
merged_into: regrade-from-recorded-artifacts
name: Judge integrity as a pure function of a sealed evidence bundle
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Sandbox probes write events into a sealed evidence bundle (actions, resource and network manifests, verifier inputs, reward provenance); the checker is a pure function of it, so archived runs can be re-judged without rerunning the agent.

## Sources
- notes/items/arxiv-org-abs-2609-11028.md: secs 4.4, 5; only declared artifacts reach grading and the score must come from trusted grader output; no public code found

## History
- 2026-11-16 b18: created from BenchShield
- 2026-11-16 f-b18: merged into regrade-from-recorded-artifacts (verifier b18: that technique already prescribes re-scoring recorded artifacts with a new checker without rerunning the agent, against a recorded manifest)
