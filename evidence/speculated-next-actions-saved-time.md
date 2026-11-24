---
name: Speculatively pre-running predicted next actions saved time with an unchanged final trajectory in the authors' agent environments
kind: finding
attached_to:
  - {to: overlap-tool-work-with-generation, as: evidence+}
---
A fast speculator predicted the agent's next action with up to 55% accuracy; across 5 runs of one reported setting, 3 predictions gave an average 19.5% time saving at 54.7% accuracy, with the final trajectory identical to non-speculative play.

## Sources
- sources/web/arxiv-2510-04371.md: Speculative Actions (Ye et al.); environments gaming, e-commerce, web search and OS tuning, savings vary by domain; the note does not say which environment the 5-run figures come from, and the identical-trajectory claim is worded for play (games); extra speculative calls raise cost when pricing is per call or token

## History
- 2026-11-24 b184: created; evidence+ on overlap-tool-work-with-generation
