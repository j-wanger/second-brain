---
name: Select affected tests by walking reverse dependencies from the change
kind: technique
attached_to:
  - {to: validate-test-selection-against-full-suite, as: technique}
---
From the changed files, walk declared build dependencies in reverse to find the affected test targets, and run each affected target once per batch, at its latest affecting change.

## Sources
- notes/items/doi-org-10-1109-icse-seip-2017-16.md: Google TAP's selection baseline, Section II; misses dependencies the build files do not declare
- notes/items/mill-build-org-blog-3-selective-testing-html.md: Mill diffs stored input hashes and walks reversed edges breadth-first; a changed tool or runtime version selects everything and records why

## History
- 2026-11-16 b35: created from the TAP paper
- 2026-11-16 b39: Sources line added from Mill's selective-testing post
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: the per-change selector the idea gates; its stated misses (undeclared dependencies) are what the replay must measure
