---
name: Memory capture drops claims that a tool can't do something
kind: technique
attached_to:
  - {to: gate-writes-by-expected-lifespan, as: technique}
---
Filter memory captures with deterministic patterns: drop raw errors and transient failures such as rate limits or out of memory, and store the fix or missing config, never a claim that a tool can't do something.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: skills/shared-references/capture-antipatterns.md, tools/capture_filter.py; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; keeps transient failures and negative tool claims out of durable memory
