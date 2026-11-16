---
name: Re-grade the same output once and count flips
aliases: [grader noise probe]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Grade the same output a second time; the number of verdicts that flip measures the grader's own noise, as a same-commit retry measures test flakiness.

## Sources
- notes/items/mill-build-org-blog-4-flaky-tests-html.md: the note author's proposal by analogy with same-commit retries; unmeasured

## History
- 2026-11-16 b7: created from Li Haoyi's flaky tests post
