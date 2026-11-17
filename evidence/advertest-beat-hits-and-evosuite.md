---
name: "Test-versus-mutant agents detected more real bugs"
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
On 200 Defects4J bugs with DeepSeek-v3.2, the test-versus-mutant loop detected 66.6% against HITS 61.4% and EvoSuite 44.4% (McNemar p = 0.0026); with GPT-OSS-120B 57.1% against 33.9%; cost $0.27 to $0.55 per method.

## Sources
- notes/items/arxiv-org-abs-2602-08146.md: Tables 1-2; white-box, both agents see source

## History
- 2026-11-16 b55: created, from the AdverTest paper note
