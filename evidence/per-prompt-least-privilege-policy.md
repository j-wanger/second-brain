---
name: Derive a least-privilege tool policy from each user prompt
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
A fast model turns the user's prompt and the tool list into per-tool allow, deny or ask-user policies, cached per prompt; a second model call checks each tool call against that policy before it runs.

## Sources
- sources/repos/google-gemini__gemini-cli.md: Conseca policy-generator.ts and policy-enforcer.ts; with no content generator it allows by default; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
