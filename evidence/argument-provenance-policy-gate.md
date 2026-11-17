---
name: Gate each tool call on where its arguments came from, deny by default
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Before a tool runs, check its arguments' provenance: allow listed read-only tools, deny a state-changing call whose control-flow dependencies are not public, require named fields, such as a recipient, to come from the user, and deny when no policy matches.

## Sources
- notes/items/gh-google-research-camel-prompt-injection.md: CaMeL security_policy.py and make_trusted_fields_policy; a denial stops the run

## History
- 2026-11-17 b72: created from CaMeL
