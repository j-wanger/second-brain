---
name: Redact error text that depends on untrusted data before a retry
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
When a failed plan's error goes back to the planning model for a retry, replace any exception text that depends on untrusted data with a redaction note, so the error channel cannot carry an injection.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL format_camel_exception; up to 10 retries
- sources/repos/google-research__camel-prompt-injection.md: later study of privileged_llm.py: the planner is also told executed lines keep their variables and not to re-run side-effecting calls; max_attempts 10

## History
- 2026-11-17 b72: created from CaMeL
- 2026-11-17 b129: Sources line from the CaMeL repo study; statement unchanged
