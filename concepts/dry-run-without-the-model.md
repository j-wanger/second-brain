---
name: Debug the code around the model with a dry run that skips it
aliases: [model-free dry run, synthetic-output dry run]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: test-model-output-readers-with-real-shapes, type: contrasts, why: "both exercise the code around the model without a live call; that one tests readers with fixtures faithful to the actual interface, this one emits synthetic output to reach the non-model paths"}
---
Use model-free tests or safe dry runs with contract-faithful synthetic outputs to check surrounding software without unintended external actions. Their success does not establish model judgment or live-integration behaviour.

## Implementations
- sources/repos/langfuse__langfuse.md: new CI agents get a dry-run input that skips the model and emits synthetic structured output, so validation, patch and no-publish paths can be debugged without model spend (unmeasured)
- sources/repos/thedotmack__claude-mem.md: a media eval harness defaults to dry run with zero model calls and an injected caller; live runs need spend and token bounds, and dry-run or mock success never counts as model qualification (unmeasured)
- bound: sources/web/arxiv-2601-18827.md: structural agent tests replace the LLM with a scripted object of the same interface, switching to the real model at chosen points; the authors warn that an all-mocked integration test gives no insight into the integration (qualitative evaluation)

## History
- 2026-11-18 f-b138: created (verifier b138, log 18854): b138's store_gap said no idea covers a model-free dry run, which PROCESS makes new; the langfuse line moved here from test-model-output-readers-with-real-shapes
- 2026-11-22 b176: fake-model-server-e2e attached as technique: second independent source sources/repos/vincentkoc__tokenjuice.md (second-source pass)
- 2026-11-24 b182: refined with the claude-mem repo study; statement unchanged
- 2026-11-24 b184: bound line from a structural agent-testing paper (all-mocked integration tests check nothing about the integration); statement unchanged
- 2026-11-26 harness-engineering closeout: statement replaced per the owner's walkthrough answer on harness-engineering/2 (sources/owner/2026-11-26-walkthrough-harness-engineering-2-model-output-contracts.md); reviewer-accepted wording (review/harness-engineering-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to test-model-output-readers-with-real-shapes)
