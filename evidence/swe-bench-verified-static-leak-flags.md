---
name: A static scan flagged one in seven SWE-bench Verified tasks as possibly leaking the answer
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
A static leakage scan of all 500 SWE-bench Verified instances took 0.44 seconds and flagged 69 (13.8%); 8 link the exact pull request that is their own gold patch. It shows the answer reachable, not exploited.

## Sources
- sources/repos/bugyal__skeptic.md: results 2026-09-25-leakage; of 6 diff-flagged instances only 1 is a real leak, so the check is a WARN; the official harness runs without network; all 8 self-linking instances are Django

## History
- 2026-11-17 b117: created from the skeptic repo study
