---
name: A shorter tool schema with hints in responses raised success
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
Cutting one search tool's schema from 1,570 to 695 tokens per call, with its teaching text moved into response hints, raised task success from 49/54 to 52/54 and cut tokens per task from 7.0k to 5.3k.

## Sources
- sources/repos/NousResearch__hermes-agent.md: session_search_schema A/B, 108 runs, 3 models, minimal agent loop, programmatic oracles

## History
- 2026-11-17 b100: created from the Hermes Agent repo study
