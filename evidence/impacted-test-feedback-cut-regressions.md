---
name: Impacted-test feedback cut regressions while the agent submitted less
kind: finding
attached_to:
  - {to: obligations-before-prohibitions, as: evidence+}
  - {to: self-correction-needs-external-signal, as: evidence+}
---
On 100 instances with one 30B model, running impacted tests after the first edit and feeding failures back cut test-level regressions from 6.08% to 1.82%, while resolution fell 31% to 29% and empty patches rose from 14% to 26%.

## Sources
- notes/items/arxiv-org-abs-2603-17973.md: TDAD Table 4, Qwen3-Coder 30B, SWE-bench Verified; no significance tests; the arm also had a file-to-test map, so map and feedback loop are confounded
- notes/items/arxiv-org-abs-2603-17973.md: a second phase (25 instances, Qwen3.5-35B, OpenCode) moved resolution 24% to 32% with regression 0% in both arms

## History
- 2026-11-16 b51: created from TDAD
