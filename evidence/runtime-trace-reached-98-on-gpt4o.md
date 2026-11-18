---
name: Runtime-trace debugging on GPT-4o reached 98.2% on HumanEval
status: dropped
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
With GPT-4o debugging Reflexion seed programs, runtime-trace debugging reached 98.2% accuracy on HumanEval. No seed baseline or trial count is stated for this result.

## Sources
- sources/repos/FloridSleeves__LLMDebugger.md: README update; gpt-4o-2024-05-13 only, HumanEval only

## History
- 2026-11-17 b94: created from the LDB repo note
- 2026-11-17 f-b94: dropped (verifier b94, log 13802): an absolute score with no seed baseline or no-debugger arm cannot show runtime-trace debugging helped; no Implementations line added, since debug-from-runtime-facts already holds the LDB paper and repository lines
