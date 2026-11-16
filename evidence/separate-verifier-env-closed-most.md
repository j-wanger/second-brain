---
name: A separate verifier environment closed most exposed reward paths
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Tested alone, a separate verifier environment removed 82-95% of exposed packages on four integrity dimensions; seccomp and egress blocking each removed 2%, and a fresh environment per trial removed nothing. Failure handling stayed exposed under every mechanism.

## Sources
- notes/items/arxiv-org-abs-2609-11028.md: RQ4, sec 6.5; failure handling and semantic adequacy concern how the grader reads a result, not who can reach it, so isolation cannot fix them

## History
- 2026-11-16 b18: created from BenchShield
