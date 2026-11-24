---
name: On HSC-Bench's 1,039 tasks, the models leading code localization were not all those leading state-dependent continuation
kind: finding
attached_to:
  - {to: score-resumption-after-handoff, as: evidence+}
---
On HSC-Bench (300 repository evidence-recovery and 739 state-dependent continuation tasks), structured handoff state improved evidence recovery for every model, but the models leading code localization were not identical to those leading continuation.

## Sources
- sources/web/arxiv-2610-36523.md: only the abstract and introduction were read; the quoted text does not compare against an uninterrupted solve rate

## History
- 2026-11-24 b189: created from the HSC-Bench paper, against score-resumption-after-handoff
- 2026-11-24 f-b189: verifier b189 (log 23609): name says 'were not all those', keeping the source's 'not identical' hedge rather than implying no overlap; statement and evidence+ unchanged
