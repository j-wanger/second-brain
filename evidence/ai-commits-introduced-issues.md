---
name: About one in eleven AI-attributed commits introduced a static-analysis issue
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Across 302.6K AI-attributed commits, 9.1% introduced at least one lint or Semgrep issue, from 7.5% (Copilot) to 14.8% (Gemini); of 484K introduced issues, 89.3% were smells, 6.0% correctness and 4.7% security.

## Sources
- notes/items/arxiv-org-abs-2603-28592.md: 6,299 repos, Python/JS/TS; issue validity precision 85.9%; only commits with explicit AI trailers

## History
- 2026-11-17 b74: created from the AI commit debt study (2603.28592)
