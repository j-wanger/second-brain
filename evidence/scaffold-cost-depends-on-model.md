---
name: One scaffold's cost and success changed sharply with the model
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
One coding scaffold used 181 calls and 8.1M input tokens per issue for 10% resolved with GPT-4o-mini, but 35 calls and 440k tokens for 28% with Qwen3-32B.

## Sources
- notes/items/arxiv-org-abs-2509-09853.md: SWE-Effi, single runs on 50 SWE-bench Verified issues, no variance or significance tests

## History
- 2026-11-16 b16: created from SWE-Effi
