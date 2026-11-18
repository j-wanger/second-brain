---
name: A send to a departed peer fails and says why
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a message's recipient has departed, the send returns failure with a non-zero result naming the cause and the recovery path, instead of an unconditional success.

## Sources
- sources/repos/cooperbench__CooperBench.md: MessagingConnector.send; unmeasured after the fix

## History
- 2026-11-17 b120: created from the CooperBench repo study
