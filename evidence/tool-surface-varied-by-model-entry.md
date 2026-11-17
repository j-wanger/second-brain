---
name: A harness gave different models different tools without saying so
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
In one coding-agent harness, either of two multi-agent off switches alone still exposed a spawn-agent tool, giving extra rollouts and invalid runs; a model without a catalog entry silently got no patch-editing tool.

## Sources
- sources/repos/VectorSpaceLab__AgentSWE.md: builders/codex/README.md, Codex 0.144.1; 'measured' with no counts given; the missing tool is the paper's non-GPT builders' tool gap

## History
- 2026-11-17 b108: created from the AgentSWE repo
