---
name: Agents waited on dead peers and were told lost messages arrived
kind: finding
attached_to:
  - {to: coordinate-for-agent-death, as: evidence+}
  - {to: tool-output-states-its-limits, as: evidence+}
---
Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer. Sends to departed peers were lost 31% of the time (16 sent, 11 delivered) while returning success.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; 8 pairs for the loss rate, one trajectory for the wait; the sender's summary then claimed coordination was ongoing before a conflicting patch

## History
- 2026-11-17 b120: created from the CooperBench repo study
