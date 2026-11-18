---
name: "Normalize provider usage to one token tuple before pricing"
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Map each provider's usage shape to one tuple (fresh input, cache read, cache write, output) before pricing, and price cached tokens separately per model.

## Sources
- notes/items/gh-princeton-pli-hal-harness.md: hal/utils/weave_utils.py _normalize_usage over OpenAI, Anthropic and Bedrock; not run
- sources/repos/ccusage__ccusage.md: ccusage adapters normalize each CLI's usage to one shape and price each token bucket at the event's timestamp; the long-context tier is chosen by the whole context, cached tokens included
- sources/repos/eth-sri__testsuitebench.md: summarize_agent_runs.py maps counters to uncached input, cached input and output (one vendor bills cache writes as input, another counts cached inside input); a missing trajectory is a visible status

## History
- 2026-11-16 b69: created from the HAL harness repo
- 2026-11-17 b118: Sources line from the ccusage repo; statement unchanged
- 2026-11-17 b124: Sources line from the TestSuiteBench repo study; statement unchanged
