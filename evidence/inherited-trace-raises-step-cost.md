---
name: An inherited raw trace made each step dearer; dropping it added steps
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
After a mid-run model switch, a raw inherited trajectory made each strong-model step cost more through long context, with step count about the same; dropping the trajectory on downshift made the weak model take more steps, rebuilding context.

## Sources
- notes/items/arxiv-org-abs-2608-24358.md: Sec. 4.3 mechanism analysis

## History
- 2026-11-16 b59: created from The Handoff Tax
