---
type: problem
name: agent misuses its tools
---
When an agent's tools are shaped for programmers rather than for the agent, it picks the wrong tool, passes bad arguments, floods its context with output or trusts what the output seems to say.

## Ideas that would sit under it
- tool-interface-is-context (names, descriptions, outputs and errors written and tuned for the agent)
- consolidate-tools-by-task (overlapping endpoint-shaped tools distract the agent)
- tool-output-states-its-limits (agents repeat whatever scope or certainty tool output claims)

## Checked against
Closest existing hub, context-budget: "When everything the agent might need competes for a fixed context window, loading too much costs tokens and accuracy, and dropping too much loses state the work needs." A wrong tool choice or a malformed argument is not a budget failure. Also checked missing-information: "When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking." A badly described tool was given; the agent misreads it rather than lacking it.
