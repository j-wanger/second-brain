---
name: Block the agent's stop while gates are unmet, with a no-progress release
aliases: [stop hook gate]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook blocks an agent session from ending while its gates are unmet or stale, releases after 6 blocks with the same gate fingerprint, allows the stop on any internal error, and skips gates whose inputs are unchanged.

## Sources
- notes/items/gh-kensuh-open-agent-harness.md: a 183-line hook in one harness; read, not run (unmeasured)
- notes/items/gh-keyboardsamurai-mutagate.md: mutagate blocks Stop per target at most 2 rounds, then warns and allows; agent-caused errors block once, infrastructure errors never block

## History
- 2026-11-16 b9: created from open-agent-harness
- 2026-11-16 b53: Sources line from mutagate
- 2026-11-18 b135: Sources line from the mutagate repo study; statement unchanged
- 2026-11-18 f-b135: keyboardsamurai__mutagate line removed (verifier b135, logs 18606 and 18607): the b53 note line already records the 2-round release and the agent-caused versus infrastructure error rule
