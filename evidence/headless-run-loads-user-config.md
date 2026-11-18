---
name: A headless agent run loaded the user's instructions and hooks by default
kind: finding
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: evidence+}
---
Launching a coding-agent reviewer with no settings sources cut its input from about 155,000 tokens to about 4,500 and hook events from 11 to none; by default a project instruction-file canary had been followed.

## Sources
- sources/repos/openqodex__openqodex.md: docs/internal-reviewer-drivers.md; single comparison runs on one machine and one CLI version; the token figure depends on that user's global instructions

## History
- 2026-11-18 b147: created from the OpenQodex repo study
