---
name: Seal eval packs so regrading stays apart from reproducing
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Seal each eval pack with its scenarios, original grades and the grader's dependency hashes, so regrading under corrected criteria stays apart from reproducing the original grade; a score change under new criteria is a reassessment, not model improvement.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: schema-v2 packs freeze scenarios, grades and grader runtime hashes; improvement is compared only under the same criteria and grader

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
