---
name: A verbatim event store matched a typed memory pipeline
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On 180 multi-session trap cells, no memory passed 21/180, verbatim event memory 82/180 and a typed-plus-raw pipeline 83/180; a hosted store of literals reached 97/180. In a second fold the pipeline against verbatim was 95 vs 89 (clustered p=.52).

## Sources
- notes/items/arxiv-org-abs-2608-20664.md: the author's audit says 18 of 22 v1 traps are recall-verbatim, so most traps reward carrying one token forward and a verbatim store does well by construction
- sources/repos/iroiro147__dreambench-swe.md: repo study of the v2 fold: no memory 21/180, verbatim B5 89/180, typed+raw hybrid 95/180; hybrid vs B5 Holm p 1; baselines are synthetic harness substitutes

## History
- 2026-11-16 b18: created from DreamBench-SWE
- 2026-11-17 b133: Sources line from the DreamBench-SWE repo study; statement unchanged
