---
name: A reproduction reward counted a word in stdout
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A reproduction-test reward counted the word "resolved" in the test script's output, which a single print statement would satisfy; exit codes and parsed test results were not used.

## Sources
- notes/items/gh-r2e-gym-r2e-gym.md: read in code, not exploited in a run

## History
- 2026-11-16 b14: created from R2E-Gym
