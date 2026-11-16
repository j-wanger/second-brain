---
name: Keep only the items that evade several baseline attempts
kind: technique
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: technique}
---
Have a model write 10 test suites without seeing the candidates, run each candidate against all 10, keep those that evade more than 3, then keep the top 50% by survival.

## Sources
- notes/items/aclanthology-org-2026-findings-acl-1976.md: SWE-Mutation self-play, sec 3.1.5; one model writes the filter suites, so difficulty may be tuned to it, and a crashed run counts as an evasion

## History
- 2026-11-16 b25: created from SWE-Mutation
