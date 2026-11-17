---
name: Code filters between generating agents, admission by a unique kill
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Between model steps keep a mutant only if it builds, passes the existing tests and differs from the original; keep a test only if it builds, repeatedly passes on the original and kills a mutant no existing test kills.

## Sources
- notes/items/arxiv-org-abs-2501-12862.md: ACH Section 3
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: each test builds, passes and is not flaky, and kills a mutant no existing test kills; relevance and style are left to human review

## History
- 2026-11-16 b25: created from ACH
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
