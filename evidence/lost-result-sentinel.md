---
name: Mark where context management dropped a tool result
kind: technique
attached_to:
  - {to: model-history-changed-only-where-content-enters, as: technique}
---
Where context management drops a tool result, leave a fixed sentence saying the result was lost to truncation, so the model knows it existed rather than finding it silently missing.

## Sources
- sources/repos/google-gemini__gemini-cli.md: profiles.ts sentinels lostToolResponse and continuation; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
