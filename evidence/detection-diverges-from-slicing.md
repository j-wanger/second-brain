---
name: Detection and slice-based checked coverage disagree widely
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Against dynamic slicing, 4,763 branch outcomes were detected by a failing test but not credited by slicing, and 19% of slice-credited outcomes were not detected.

## Sources
- notes/items/arxiv-org-abs-2610-33708.md: Sec. 4; Slicer4J failed on 3 of 11 projects

## History
- 2026-11-16 b27: created from Veritas
