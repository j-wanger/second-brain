---
name: Debug the code around the model with a dry run that skips it
aliases: [model-free dry run, synthetic-output dry run]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: test-model-output-readers-with-real-shapes, type: contrasts, why: "both exercise the code around the model without a live call; that one insists fakes keep real response shapes, this one emits synthetic output to reach the non-model paths"}
---
Give an agent workflow a dry-run mode that skips the model step and emits synthetic structured output, so the paths around it (validation, artifacts, publishing) can be exercised and debugged without model spend.

## Implementations
- sources/repos/langfuse__langfuse.md: new CI agents get a dry-run input that skips the model and emits synthetic structured output, so validation, patch and no-publish paths can be debugged without model spend (unmeasured)
- sources/repos/thedotmack__claude-mem.md: a media eval harness defaults to dry run with zero model calls and an injected caller; live runs need spend and token bounds, and dry-run or mock success never counts as model qualification (unmeasured)
- bound: sources/web/arxiv-2601-18827.md: structural agent tests replace the LLM with a scripted object of the same interface, switching to the real model at chosen points; the authors warn that an all-mocked integration test gives no insight into the integration (qualitative evaluation)

## History
- 2026-11-18 f-b138: created (verifier b138, log 18854): b138's store_gap said no idea covers a model-free dry run, which PROCESS makes new; the langfuse line moved here from test-model-output-readers-with-real-shapes
- 2026-11-22 b176: fake-model-server-e2e attached as technique: second independent source sources/repos/vincentkoc__tokenjuice.md (second-source pass)
- 2026-11-24 b182: refined with the claude-mem repo study; statement unchanged
- 2026-11-24 b184: bound line from a structural agent-testing paper (all-mocked integration tests check nothing about the integration); statement unchanged
