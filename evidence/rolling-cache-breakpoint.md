---
name: Put the cache breakpoint on the last block of every step
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
In a multi-step agent, put the prompt-cache breakpoint on the last content block of every request so each step reuses the previous step's prefix.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: bench/backends/anthropic.py and the Sonnet 5 analysis; affects billing only
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: SICA's Anthropic provider marks the last message of every call as a cache breakpoint, beside the system prompt; the README says high token counts are normal for such agents (unmeasured)
- sources/repos/NousResearch__hermes-agent.md: 4 breakpoints: the static system prefix, the end of the system prompt and the last 2 non-system messages, one shared TTL
- sources/repos/R2E-Gym__R2E-Gym.md: agent.py marks the tool list and the last three user or tool messages ephemeral for Anthropic models
- sources/repos/THU-Agent__continual-harness-evolution.md: a Terminal-Bench 2 baseline marks the most recent 3 messages with ephemeral cache_control; unmeasured
- sources/repos/anthropics__claude-quickstarts.md: system prompt plus last 3 body blocks, re-set each turn
- sources/repos/augmentcode__augment-swebench-agent.md: cache breakpoints on the last 4 messages of every request, the most the API allows; unmeasured

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
- 2026-11-17 f-b92: measured result moved out of the statement to its own finding, system-prefix-cache-left-tail-uncached (verifier b92, log 13655)
- 2026-11-17 b99: Sources line from the SICA repo study
- 2026-11-17 b100: Sources line from the Hermes Agent repo study
- 2026-11-17 b103: Sources line from the R2E-Gym repo study
- 2026-11-17 b106: Sources line from the continual-harness-evolution repo; statement unchanged
- 2026-11-17 b113: Sources line from the claude-quickstarts repository; statement unchanged
- 2026-11-17 b115: Sources line from the Augment SWE-bench agent repo; statement unchanged
- 2026-11-18 b157: Sources line from the meta-harness Terminal-Bench 2 artifact repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20894): meta-harness-tbench2-artifact line removed: its anthropic_caching.py is the same file the THU-Agent line already cites, vendored from meta-harness; one file is not two sources; statement unchanged
