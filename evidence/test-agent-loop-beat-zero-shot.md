---
name: A test-writing agent loop with run feedback beat a single zero-shot call
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On 1210 files, an agent loop fed test output and coverage beat zero-shot GPT-4o: pass@1 84.3% vs 64.0%, mutation score 33.8% vs 18.4%, at $0.63 per file. One model, no variance; on a 45-program subset the gap was not significant.

## Sources
- notes/items/arxiv-org-abs-2503-14713.md: TestForge, Table 1; the subset gap had p = 0.07

## History
- 2026-11-17 b79: created from TestForge
