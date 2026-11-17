---
name: A differentiating test is stable on one side, failing on the other
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Rerun each candidate test 20 times under both versions; count it as telling them apart only if it always passes under one and fails at least once under the other.

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff framework.py filter_flaky
- notes/items/gh-microsoft-swe-bench-live.md: validation runs pre-fix tests once but post-fix three times, so a flaky test passing once before the fix drops out of fail-to-pass; the note says filter both sides
- sources/repos/ZJU-CTAG__PatchDiff.md: the repo again; flaky_iterations=20, intersecting always-passed sets and uniting once-failed sets across runs

## History
- 2026-11-16 b25: created from the PatchDiff study
- 2026-11-17 b68: Sources line from SWE-bench-Live
- 2026-11-17 b109: Sources line from the PatchDiff repo study
