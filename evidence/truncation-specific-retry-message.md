---
name: Tell a cut-off model to be brief, not how the format works
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
  - {to: tool-interface-is-context, as: technique}
---
When a reply fails to produce a tool call, check whether it hit the output token limit; if so, tell the model it was cut off and to respond more concisely, instead of repeating the format instructions.

## Sources
- sources/repos/SWE-agent__mini-swe-agent.md: swebench.yaml format-error template keyed on finish_reason (unmeasured)
- sources/repos/THU-Agent__continual-harness-evolution.md: the seed agent's mini.yaml format-error template, keyed on finish_reason; unmeasured
- sources/repos/YanShuo1992__PCE.md: a reply cut at max_tokens without a complete tool call is not treated as finished; the harness asks for the single next tool call, under a per-episode truncation budget (unmeasured)

## History
- 2026-11-17 b104: created from the mini-swe-agent repo study
- 2026-11-17 m-b103: merged truncated-turn-error-says-why (b106, continual-harness-evolution seed agent) into this item: the same finish_reason-keyed format-error message; its Sources line and its tool-interface-is-context attachment moved here
- 2026-11-17 b108: Sources line from the PCE repo
