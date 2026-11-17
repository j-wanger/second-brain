---
name: List by name what a clipped context left out
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a diff exceeds the budget, drop extra context lines and delete-only hunks, pack files largest-first, and list by name the files that did not fit, so the model knows what it did not see.

## Sources
- notes/items/gh-the-pr-agent-pr-agent.md: get_pr_diff and pr_generate_compressed_diff; omitted files listed as additional added, modified or deleted files; unmeasured
- sources/repos/The-PR-Agent__pr-agent.md: the deeper repo study: files sorted by language then token count, packed to a soft budget (1500 output tokens reserved), leftover files listed by name to a hard budget (1000); unmeasured
- sources/repos/VirtusLab__orca.md: BoundedDiff.scala caps a review diff at 128 KiB by whole file sections, then a trailer naming every other file with line counts, so no reviewer judges a fragment; unmeasured
- sources/repos/ZZR0__SWRench.md: npr_review.py reuses the scheme: largest files first, 1500 soft and 1000 hard output reserve, overflow files listed by name, tokens estimated as characters/3; unmeasured

## History
- 2026-11-16 b54: created from PR-Agent
- 2026-11-17 b106: Sources line from the PR-Agent repo study; statement unchanged
- 2026-11-17 b108: Sources line from the Orca repo
- 2026-11-17 b109: Sources line from the SWRBench repo study
