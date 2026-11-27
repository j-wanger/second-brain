---
name: Test the code that reads model output against real response shapes
aliases: [LLM-dependent harness code, contract-faithful fakes, model-output readers]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: a pass rate or coverage number hides weak code; differs: that one tracks structure over iterations, this one how the harness code that reads model output is tested"}
---
Test model-output readers and the paths that use their results with fixtures faithful to the actual interface, recorded or constructed. Check important resulting actions and state, and keep assumptions in fakes distinct from observed behaviour.

## Implementations
- notes/items/arxiv-org-abs-2610-04921.md: a study of ten agent harnesses and a test generator whose contract rules keep real response shapes and put fakes at the real binding
- notes/items/gh-qodo-ai-qodo-cover.md: Qodo Cover records real model responses so its integration tests replay them without API calls
- sources/repos/FailproofAI__failproofai.md: an assistant drafting eval code first reads which payload keys real sessions carried in the last seven days, so the code reads keys that exist, then tests it on up to five recent sessions (unmeasured)
- sources/repos/langfuse__langfuse.md: new CI agents get a dry-run input that skips the model and emits synthetic structured output, so validation, patch and no-publish paths can be debugged without model spend (unmeasured)
- sources/repos/opendev-to__opendev.md: note extraction and memory consolidation reuse a selector that parses the reply as a JSON array of filenames, so a prose reply errors: extraction writes nothing and consolidation falls back to concatenation (the case to avoid, inferred from code, unmeasured)
- sources/repos/qodo-ai__qodo-cover.md: record_replay_manager.py stores real responses under source, test-file and prompt hashes, with a fuzzy match (threshold 95, first 1000 prompt characters) on a miss (unmeasured)
- sources/repos/skillberry-ai__cap-evolve.md: optimizer code parsing tool returns assumed the original shape, so a candidate that changed it produced phantom defects (unmeasured)
- sources/repos/slopus__happy.md: real captured fixtures, never hand-edited (unmeasured)
- sources/repos/review-bench__ReviewBench.md: an agent contract says to cap findings and check the model's JSON reply parses before exiting; truncation lost one pull request (unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: each frame-replay fixture is marked live or synthesized, since a synthesized one only locks dispatch against refactoring and does not prove the backend emits those shapes; an adapter version bump fails a pin test until re-captured (unmeasured)

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper as a child of answers-code-reads-go-through-typed-tools (adds: how to test the reading code, with contract-faithful fakes)
- 2026-11-16 b44: hook-factory-drifted-from-schema (evidence+) and contract-test-per-hook-event (technique) attached from the hookify plugin; statement unchanged
- 2026-11-16 f-b42: statement corrected and parent removed (verifier b42, log 5981): the source says the code's branches, not its tests, check presence or shape; the idea does not specialise answers-code-reads-go-through-typed-tools
- 2026-11-16 f-b42: contract-test-generator-found-past-bugs (evidence+) attached (verifier b42, log 5987); statement unchanged by this line
- 2026-11-16 b67: refined with Qodo Cover; statement unchanged
- 2026-11-17 b75: evidence attached from goose; statement unchanged
- 2026-11-17 b75: evidence attached from pi-deadloop; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the failproofai repo study
- 2026-11-18 b138: Implementations line from the langfuse repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenDev repo study; statement unchanged
- 2026-11-18 b150: refined with the Qodo Cover repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the cap-evolve repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the Happy repo study; statement unchanged
- 2026-11-18 f-b152: Implementations line from the ReviewBench repo study (verifier b152 missed item, log 20327): the agent-contract advice to cap findings and check the model's JSON parses was folded into another line's quote and never stored; statement unchanged
- 2026-11-18 f-b138: langfuse__langfuse line moved to the new idea dry-run-without-the-model (verifier b138, log 18854): the source emits synthetic output, so it does not show fakes keeping real response shapes
- 2026-11-23 b181: refined with the KiroCrew repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement replaced per the owner's walkthrough answer on harness-engineering/2 (sources/owner/2026-11-26-walkthrough-harness-engineering-2-model-output-contracts.md); reviewer-accepted wording (review/harness-engineering-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
