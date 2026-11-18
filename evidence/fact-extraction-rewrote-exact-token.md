---
name: LLM fact extraction rewrote an exact token, so recall was byte-wrong
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
A hosted memory store retrieved the right memory, but its LLM fact extraction rewrote an ASCII hyphen in a planted marker to U+2011, so the recalled value was wrong; it passed 6/66 cells (b=46, c=0 against a raw-keeping system).

## Sources
- sources/repos/iroiro147__dreambench-swe.md: MEM0-ROW-FOLD-REPORT.md; supplemental comparison outside the preregistered family, one pinned hosted configuration; in the v2 fold it scored 0.117, equal to no memory

## History
- 2026-11-17 b133: created from the DreamBench-SWE repo study
