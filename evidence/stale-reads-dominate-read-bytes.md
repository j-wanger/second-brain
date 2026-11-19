---
name: Most file-read bytes in context were stale
kind: finding
attached_to:
  - {to: drop-superseded-file-reads, as: evidence+}
---
In one compression tool's measured agent traffic, 67% of file-read bytes in context were stale (the file was edited later) and 12% superseded (the file was read again).

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: the vendor's own traffic; unverified for other harnesses
- sources/repos/headroomlabs-ai__headroom.md: read_lifecycle.py docstring, 67% stale, 12% superseded, 20% fresh; corpus not given

## History
- 2026-11-16 b60: created from the Headroom repo study
- 2026-11-17 b130: Sources line from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to cut-refetchable-context-first (consolidation): most read bytes stale or superseded: tool output is cuttable
- 2026-11-19 f-b169: verifier b169 (log 22673): moved from cut-refetchable-context-first to the technique drop-superseded-file-reads (evidence+): the 67% stale and 12% superseded shares measure that technique's gain, as its Sources line says, not the broader rule
