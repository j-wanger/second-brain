---
name: Log every message and output with timestamps; mine the logs for repeats
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Log every agent message and command output with timestamps so runs can be replayed, and have an agent mine those logs for repeated failures.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: unmeasured

## History
- 2026-11-16 b34: created from the self-driving codebases post
