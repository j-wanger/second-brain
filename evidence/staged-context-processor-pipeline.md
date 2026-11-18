---
name: Manage context as staged processors on a token budget
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Manage context in triggered stages on a budget (retain 65000, max 150000 tokens): new messages get masking above 8000 and distillation above 15000; over budget, distill above 3000, truncate nodes to 4000; a backstop snapshots state.

## Sources
- sources/repos/google-gemini__gemini-cli.md: context/config/profiles.ts stages Immediate Sanitization, Normalization and Emergency Backstop; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
