---
name: A test-label-trained verifier picked well below what the samples held
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
With one 32B coding agent on SWE-Bench Verified, Pass@8 was 37.8% but Best@8 with a verifier trained on test-result labels was 29.8%; at k=16, 42.8% against 32.0%.

## Sources
- notes/items/gh-swe-gym-swe-gym.md: SWE-Gym section 4.1; the verifier is trained on one example per run (issue, viewed code, before and after code) labelled by the test result, positives capped at 2 per task; one agent, one benchmark

## History
- 2026-11-16 b24: created from SWE-Gym
