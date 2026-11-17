---
name: Count a fix verified only if the agent re-ran the reproducer and it showed the fix
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A trajectory-judge rubric marks a fix verified only if the agent re-ran its reproducer and the output shows the bug gone; no rerun, a persisting bug or inconclusive output all count as unverified, and booleans must match the reasoning.

## Sources
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: analyze_reproducers.py judge prompt

## History
- 2026-11-17 b86: created from the study's supplementary repo
