---
id: harness-engineering/1
theme: harness-engineering
question: Code or a model call for each step
status: proposed
ideas:
- answers-code-reads-go-through-typed-tools
- deterministic-baseline-first
- durable-writes-run-by-the-harness
- keep-agent-operated-processes-as-code
---
**Default:** where code can do a step, use code; build the rule-based version first, add a model call only if it beats that baseline, and let cheap code checks gate the paid model step [[deterministic-baseline-first]]. An abstaining checker answers fewer cases but answers them right [[abstaining-checkers-beat-models-on-their-subset]]. When code consumes an agent's answer, take it through a tool call with typed fields [[answers-code-reads-go-through-typed-tools]]. A write that must persist runs as a harness command, not a model tool call [[durable-writes-run-by-the-harness]]. Processes the agent operates live in files it can read [[keep-agent-operated-processes-as-code]]. Test the code that reads model output against real response shapes [[test-model-output-readers-with-real-shapes]].
**Why:** text formats drift and tool calls go missing silently; one loop never read its done marker, so every task ran to the round cap [[done-signal-never-read]].
**Changes when:** a step must classify input with no fixed form: there a rule-based baseline is no baseline, since rules phrased as facts escaped a regex classifier entirely while model calls caught most [[declarative-rules-escaped-form-classifiers]]. Typed answers and harness-run writes still hold.

## History
- 2026-11-23: extracted verbatim from themes/harness-engineering.md section 1; ideas placed by the principles dry run (review/principles/)
