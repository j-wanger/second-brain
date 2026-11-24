---
repo: langchain-ai__deepagents
lens: coverage
---
## Items

### instance: Deep Agents snapshots complete rendered prompts and tool lists with a fake model but treats snapshots as drift detectors, not the behavioural spec: semantic assertions stay, and focused snapshots replace a full powerset (unmeasured)
file: `openwiki/testing/testing-guide.md`
> QuickJS smoke tests render a real `create_deep_agent` graph with `CodeInterpreterMiddleware` and a deterministic fake model, then snapshot the first system message. Keep the matrix representative: no tools, mixed PTC tools, each `thread`, `turn`, and `call` persistence mode, no timeout, and nested tool schemas. The no-timeout case also has a semantic assertion that timeout language is absent; retain such assertions because snapshots are drift detectors, not the behavioral specification.
file: `openwiki/testing/testing-guide.md`
> Normal execution compares committed snapshots; a missing one is created only to fail and request a rerun. The suite exists to catch SDK prompt drift even when QuickJS itself is unchanged.
file: `libs/deepagents/tests/unit_tests/smoke_tests/snapshots/README.md`
> Use focused snapshots for individual prompt/tool features, and add combination snapshots only when features interact in prompt or tool rendering. A full powerset of every feature combination would mostly duplicate shared prompt text and make expected wording changes noisy.
decision: harness-engineering/12 (condition): Qualifies the whole-prompt Default: keep it as a drift detector next to semantic assertions, and limit combinations to features that interact.
