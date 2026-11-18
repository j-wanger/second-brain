---
name: Instrument a results pipeline so jobs in equal jobs out
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count what enters and what leaves a results pipeline, and alert when jobs in do not equal jobs out, so a lost record becomes visible instead of silently missing.

## Sources
- notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md: "What I would do differently"; unmeasured
- notes/items/claude-com-resources-articles-agentic-coding-is-straining-ci-heres-how-we-scaled.md: the note applies it to CI waits: count pushed tips against terminal runs and name any tip with no run
- notes/items/gh-ironbee-ai-code-review-benchmarks.md: successes counted against expected outcomes after each pass, because a step fell back silently; check.py confirms every judge row exists
- sources/repos/ironbee-ai__code-review-benchmarks.md: repo study: a matching step drops a review past its time limit, so crbench check verifies a verdict from every judge on every PR after each pass

## History
- 2026-11-16 b34: created from the test impact analysis post
- 2026-11-16 b34: Sources line from the second copy of the test impact analysis post
- 2026-11-16 b37: Sources line from the raw LLM code review benchmark
- 2026-11-17 b133: Sources line from the code-review-benchmarks repo study; statement unchanged
