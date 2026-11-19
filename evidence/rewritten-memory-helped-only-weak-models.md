---
name: Rewritten memory beat full context only for weak models
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
  - {to: memory-must-beat-raw-history, as: evidence+}
---
On a long-term personalization benchmark, LLM-rewritten memory beat raw full context for GPT-3.5-Turbo (Avg@4 0.231 vs 0.140), while the strongest model did best with full context (0.503 vs 0.454).

## Sources
- sources/repos/meituan-longcat__vitabench-2.0.md: README results table; 56 users, 4 rollouts, LLM-judged, no significance test; full context head-truncated at 102400 tokens

## History
- 2026-11-18 b140: created from the VitaBench 2.0 repo study
- 2026-11-19 b168: attached to memory-must-beat-raw-history as evidence+ (promotion pass): the strongest model did best with raw full context
