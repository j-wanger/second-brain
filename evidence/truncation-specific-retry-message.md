---
name: Tell a cut-off model to be brief, not how the format works
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When a reply fails to produce a tool call, check whether it hit the output token limit; if so, tell the model it was cut off and to respond more concisely, instead of repeating the format instructions.

## Sources
- sources/repos/SWE-agent__mini-swe-agent.md: swebench.yaml format-error template keyed on finish_reason (unmeasured)

## History
- 2026-11-17 b104: created from the mini-swe-agent repo study
