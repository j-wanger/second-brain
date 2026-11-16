---
name: Report empty-patch and stuck-in-loop rates beside the resolve rate
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Beside the resolve rate, report two rates code computes from each run with no judge: empty patches, and runs stuck in a loop, where stuck means the same action repeated for the last three turns.

## Sources
- notes/items/gh-swe-gym-swe-gym.md: SWE-Gym section 3, Table 3

## History
- 2026-11-16 b24: created from SWE-Gym
