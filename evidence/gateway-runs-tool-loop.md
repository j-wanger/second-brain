---
name: Run a provider-native tool's loop in the gateway
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Rewrite a provider-native tool, such as web search, to a standard function tool in the gateway; intercept the model's call, run it, and re-call the model, so every client makes one call and providers lacking the tool still work.

## Sources
- sources/repos/BerriAI__litellm.md: websearch_interception/ARCHITECTURE.md; without it one provider returned invalid_tool_input

## History
- 2026-11-17 b89: created from the litellm repo note
