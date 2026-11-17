---
name: First-call input tokens differed about 17-fold across coding harnesses
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On a one-word prompt in a minimal repo, first-call input was 31,798 tokens for Kiro (31,722 of it tool schemas), 31,480 for Claude Code (34,161 with a real profile), 17,059 for Copilot, 14,768 for Codex and 1,894 for pi.

## Sources
- notes/items/testdino-com-blog-harness-overhead-benchmark.md: vendor blog, median of three runs; four tokenizers mixed, so 5-10% gaps are ties; the pi figure is from a deprecated release
- sources/repos/VirtusLab__orca.md: a single-turn reviewer session through Claude Code measured 32,119 prompt tokens (mean of five), 83% the CLI's own system prompt and tool schemas, resent on each of 9 to 20 calls per reviewer

## History
- 2026-11-16 b40: created from TestDino's harness overhead benchmark
- 2026-11-17 b108: Sources line from the Orca repo
