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
- notes/items/gh-chenyi6758-source-mutest.md: mutest keeps a generated test only if it passes on the original and fails on its target mutant, then re-runs only the targeted mutants
- sources/repos/Amocy-Wang__MUTGEN.md: MUTGEN replication package: a failing test is reverted with its error kept for the next prompt; a passing test that leaves its target mutant alive is recorded as weak, not kept as a kill; single runs, no flakiness check read

## History
- 2026-11-16 b25: created from ACH
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
- 2026-11-17 b70: Sources line added, from mutest
- 2026-11-17 b87: refined with the MUTGEN repo note; statement unchanged
- 2026-11-17 b118: Sources line from the mutest repo study; statement unchanged
- 2026-11-17 f-b118: mutest repo Sources line removed (verifier b118: the b70 line already cites the same admission rule)
