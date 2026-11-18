---
name: On-demand skill picking was erratic and slower
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence-}
---
Under on-demand loading, success ranged 0.38 to 1.00 and was non-monotonic in library size; one setting reversed (Qwen3-8B at 20 skills: 0.68 eager, 0.38 on demand), and latency rose 15% at 50 skills.

## Sources
- notes/items/arxiv-org-abs-2609-35692.md: Table 1; distractor draw variance likely large (inferred); the probe measures picking a skill, not following it

## History
- 2026-11-17 b81: created from the progressive-disclosure skills report
