---
name: Allow a send only if the recipient may read the data
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
  - {to: lethal-trifecta, as: technique}
---
Per-tool data-flow policies check the destination against the data's readers: a direct message is allowed only if the recipient came from the user or is among the readers of the message body.

## Sources
- sources/repos/google-research__camel-prompt-injection.md: CaMeL security_policies/slack.py, using readers carried by each value; denial gives the reason; unmeasured

## History
- 2026-11-17 b129: created from the CaMeL repo study
