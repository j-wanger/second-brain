---
name: Reviewer models differed widely on critical-issue recall
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
As a raw single-call reviewer on 50 PRs, one model's critical-issue recall was 31-53% against another model's 69-81%, so the choice of checker model decides how much serious wrong work passes.

## Sources
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: reports/full-r123; the weaker model sat in tie groups 4-5 overall

## History
- 2026-11-16 b37: created from the raw LLM code review benchmark
