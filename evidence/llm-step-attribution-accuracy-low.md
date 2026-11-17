---
name: Model step-level failure attribution is right a quarter to half the time
kind: finding
attached_to:
  - {to: label-first-unrecoverable-step, as: evidence-}
---
Across surveyed methods on Who&When, model step-level failure attribution ranged from about 25% (plain prompting) to 52% (CHIEF), and about 33% on TraceElephant; agent-level attribution was much higher.

## Sources
- notes/items/gh-icyfeather233-awesome-llm-agent-trajectory-analysis.md: survey Section 4.2.5; the authors say the studies are hard to compare fairly
- notes/items/arxiv-org-abs-2505-00212.md: the original Who&When paper: GPT-4o found the failing agent 51-55% of the time against 12-29% random, but the step only 25.5% at best on short logs

- sources/repos/IcyFeather233__Awesome-LLM-Agent-Trajectory-Analysis.md: the survey's README summary, 55 papers kept of 1,652, says step-level attribution stays around 40% in common benchmark settings, benchmarks unnamed
## History
- 2026-11-16 b66: created from the trajectory-analysis survey; a limit on automating the labelling, beside critical-step-detection-weak
- 2026-11-17 b76: Sources line from the Who&When paper; statement unchanged
- 2026-11-17 b95: Sources line from the trajectory-analysis survey repo
