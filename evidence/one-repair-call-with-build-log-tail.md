---
name: One repair call with the build log tail, assertions kept
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
When a generated test fails to compile or run, make one repair call with the last 12000 characters of the build logs, told to keep meaningful assertions and not weaken the suite into smoke tests, then recheck it.

## Sources
- sources/repos/rabbit0v0__Beyond-Coverage-and-Mutation-A-Blind-Spot-Analysis-of-LLM-Generated-Unit-Tests.md: scripts/run_java_sota_pipelines.py and prompts/java_compile_repair.txt (unmeasured)

## History
- 2026-11-18 b151: created from the Beyond Coverage and Mutation repo study
