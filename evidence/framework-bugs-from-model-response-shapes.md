---
name: In five agent frameworks, some fixed bugs came from parsing or merging model responses, including atypical tool-call messages
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Of 409 fixed bugs in five agent frameworks, 11.74% were model-related; in 19 of those 48 the framework failed to parse or merge model responses, and 6 bugs came from atypical or malformed tool-call messages that bypassed parsers.

## Sources
- sources/web/arxiv-2604-08906.md: LangChain, LangGraph, CrewAI, AutoGen and SmolAgents; manual annotation of the first 100 events per issue; the 6 tool-call bugs' denominator is inferred, not stated

## History
- 2026-11-24 b184: created; evidence+ on test-model-output-readers-with-real-shapes: real, atypical response shapes broke the code that reads them
