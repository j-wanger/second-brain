---
name: A trusted-mediator approval prototype silently passed 10.0% of 1330 shell-tool abuses and marked 87.0% of normal commands uninspectable
kind: finding
attached_to:
  - {to: render-approval-from-real-action, as: mixed}
---
Offline, a prototype mediator rendering shell actions for approval silently passed 10.0% of 1330 trusted-tool abuses (GTFOBins) and marked 87.0% of 28,798 normal-usage commands (tldr) uninspectable; the same trust list bounds silent passes and drives over-prompting.

## Sources
- sources/web/arxiv-2606-02668.md: prototype; offline corpora, no users; shell commands, which are hard to decode

## History
- 2026-11-24 b189: created from the trusted-mediator approval paper, against its technique render-approval-from-real-action
