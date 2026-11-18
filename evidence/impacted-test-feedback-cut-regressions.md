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
- sources/repos/pepealonso95__TDAD.md: README and paper.tex: P2P failures 562 to 155, resolution 31% to 29%, empty patches 26% against 14%; 100 instances, no significance tests; instance-level regression moves the other way (30.2% vs 33.3%)

## History
- 2026-11-16 b51: created from TDAD
- 2026-11-16 f-b51: Phase 2 Sources line removed (verifier b51, log 7650): resolution rose and regression was 0% in both arms, so it does not support this statement; logged as none
- 2026-11-18 b148: Sources line from the TDAD repo study
