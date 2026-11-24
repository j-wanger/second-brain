---
repo: thedotmack__claude-mem
lens: coverage
---
## Items

### instance: claude-mem's media eval harness defaults to dry run with zero model calls and an injected caller; live runs need spend and token bounds, and dry-run or mock success never counts as model qualification (unmeasured)
file: `docs/media-contract-v1.md`
> prompt data. The Phase 1 harness defaults to dry run with zero calls and has
> an injected caller only. Its explicit execution path requires spend, retry,
> output-token and per-request estimate bounds, uses one request at a time, and
> records returned metering provenance before another call. A bounded request
> deadline stops unknown-charge attempts and retains the execution slot until the
> caller settles. Live callers require a durable attempt recorder. An unknown charge stops the run. An
> estimate does not guarantee the final in-flight charge fits: record actual
> overrun and stop immediately. Dry-run/mock success is never model qualification.
decision: harness-engineering/12 (condition): Makes dry run the default and limits what it can show: a dry run exercises the surrounding code but proves nothing about the model.
