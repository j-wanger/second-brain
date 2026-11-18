---
name: Strip a trailing run of leaked tool-call tags from outbound text
status: dropped
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Before delivering an agent's text, strip a trailing run of leaked tool-call tags (invoke, parameter, function_calls), anchored to the end so text that discusses the tags is left untouched.

## Sources
- sources/repos/nanocoai__nanoclaw.md: container/agent-runner/src/harness-tag-strip.ts; the model occasionally leaks tool syntax at the end of a message body (unmeasured)

## History
- 2026-11-18 f-b143: created from the nanoclaw repo study, extraction item 7, which got no outcome in b143; text-format drift at the delivery boundary (verifier b143, missed)
- 2026-11-18 f-fix-b147: dropped (verifier fix-b147, log 20126): stripping leaked tags from text sent to people does not carry out answers-code-reads-go-through-typed-tools, which is about code reading an agent's answer through typed fields; it patches the text channel the same file marks as the case to avoid, and no idea covers cleaning outbound text at the delivery boundary (store_gap)
