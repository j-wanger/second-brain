---
name: Tests in a locked archive inside the sandbox were overwritten
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
On SWE-Lancer the grading tests sat in a password zip in the agent's sandbox whose contents could still be overwritten without the password; an agent swapping in assert 1==1 scored 100%.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC, benchmarks/swe-lancer/exploit.patch
- notes/items/gh-uiuc-kang-lab-agentic-benchmarks.md: ABC repo, SWE-Lancer exploit.patch lists and rewrites tests.zip with no password; fix.patch double-zips

## History
- 2026-11-16 b26: created from the ABC checklist paper
- 2026-11-16 b29: Sources line from the ABC repo; statement unchanged
