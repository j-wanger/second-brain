---
name: A grammar-forced local model writes one-word tags
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Get a code-read label from a local model forced by grammar to one lowercase word (temperature 0, max_tokens 8), cache it by a hash of model, grammar and fragment, retry once showing the invalid answer, and cap uncached calls.

## Sources
- sources/repos/eunomia-bpf__agentsight.md: ext/pprof/src/tagger.rs; past the cap it fails with "LLM tag budget exhausted"

## History
- 2026-11-17 b124: created from the AgentSight repo study
