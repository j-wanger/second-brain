---
name: A test-line ratchet's exception grants piled up within weeks
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence+}
---
A ratchet failing changes that grow test lines unless they add a per-change grant drew 1,045 grants totalling 114,335 lines (median 54) in about ten days; seven of the baseline file's ten commits in five days reconciled test-line debt.

## Sources
- notes/items/docs-openclaw-ai-help-testing-writing-tests.md: OpenClaw's check-test-lines-ratchet, data from a clone; the gate is passed by adding a grant, and commits do reconcile or clear the debt

## History
- 2026-11-16 b35: created from OpenClaw's test-writing guide
- 2026-11-16 f-b35: unsourced 'grants carry no retirement condition' removed and moved from evidence+ on exceptions-retire-by-check to evidence+ on keep-detectors-out-of-the-objective (verifier b35, log 4755): a line-count gate whose escape route is used a thousand times in ten days is a count turned target; that idea already holds the count-gate case (earendil: line count breaks once optimized), so no new idea
