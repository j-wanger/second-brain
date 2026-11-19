---
name: Gate each tool call on where its arguments came from, deny by default
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
  - {to: permission-rules-match-the-harm, as: technique}
---
Before a tool runs, check its arguments' provenance: allow listed read-only tools, deny a state-changing call whose control-flow dependencies are not public, require named fields, such as a recipient, to come from the user, and deny when no policy matches.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL security_policy.py and make_trusted_fields_policy; a denial stops the run

## History
- 2026-11-17 b72: created from CaMeL
- 2026-11-17 b129: Sources line from the CaMeL repo study; statement unchanged
- 2026-11-17 f-b129: duplicate google-research__camel-prompt-injection line removed (verifier b129, log 17857): a second study of one repository is not a second source; the earlier CaMeL note line already cites security_policy.py, and the new line restated the statement
- 2026-11-19 b168: attached to permission-rules-match-the-harm as technique (promotion pass): the policy names where each argument came from, not just which tool runs
