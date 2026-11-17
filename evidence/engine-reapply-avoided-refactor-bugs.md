---
name: Re-applying detected refactorings with a tested engine avoided the bugs
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Using the model edit only to detect refactorings, then re-applying them to the original code with a tested engine: on 22 buggy cases holding 35 refactorings, 33 were detected, 32 re-applied, and experts judged all 22 bugs avoided.

## Sources
- notes/items/arxiv-org-abs-2411-04444.md: judged by hand; never run on the safe solutions; keeps safe but useless refactorings; bounded by what the engine supports; re-apply code unpublished

## History
- 2026-11-16 b64: created from Liu et al.'s LLM refactoring study
