---
name: Run each agent's test against other agents' fixes
aliases: [peer cross validation]
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Isolated agents each write a test and a fix; each test runs against the other agents' fixes. At equal budget this added more than 6 points of joint success, while extra pairs with random pick added at most 1.

## Sources
- notes/items/arxiv-org-abs-2610-12289.md: TestHelix Sec 3 and Table 3; five pairs instead of three added 0.67; one paper, no released code

## History
- 2026-11-16 b7: created from TestPrism (TestHelix)
