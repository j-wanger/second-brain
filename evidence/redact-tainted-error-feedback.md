---
name: Redact error text that depends on untrusted data before a retry
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
When a failed plan's error goes back to the planning model for a retry, replace any exception text that depends on untrusted data with a redaction note, so the error channel cannot carry an injection.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL format_camel_exception; up to 10 retries

## History
- 2026-11-17 b72: created from CaMeL
- 2026-11-17 b129: Sources line from the CaMeL repo study; statement unchanged
- 2026-11-17 f-b129: duplicate google-research__camel-prompt-injection line removed (verifier b129, log 17860): a second study of one repository is not a second source; format_camel_exception and the 10 retries are already cited from this repository; the not-re-run detail is not about redaction
