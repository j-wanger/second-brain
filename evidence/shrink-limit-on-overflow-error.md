---
name: On a context-exceeded error despite trimming, shrink the limit and re-trim
kind: technique
attached_to:
  - {to: learn-provider-limits-from-responses, as: technique}
---
Trim messages to the context limit before each call; if the API still reports the context exceeded, because the local token count differs from the provider's tokenizer, cut the limit by 5% and re-trim, up to 3 retries.

## Sources
- sources/repos/microsoft__debug-gym.md: debug_gym/llms/base.py (unmeasured)

## History
- 2026-11-18 b141: created from the debug-gym repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to learn-provider-limits-from-responses (consolidation): lowers the context limit after the provider refuses, planning against a limit learned from responses
