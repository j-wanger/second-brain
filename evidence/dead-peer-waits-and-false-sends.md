---
name: Agents waited on dead peers and were told lost messages arrived
kind: finding
attached_to:
  - {to: coordinate-for-agent-death, as: evidence+}
  - {to: tool-output-states-its-limits, as: evidence+}
---
Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer. Over 8 pairs, 31% of all messages were lost (16 sent, 11 delivered), each send returning success.

## Sources
- sources/repos/cooperbench__CooperBench.md: CHANGELOG.md; 8 pairs for the loss rate, one trajectory for the wait; the sender's summary then claimed coordination was ongoing before a conflicting patch

## History
- 2026-11-17 b120: created from the CooperBench repo study
- 2026-11-17 f-b120: verifier b120 (log 16788): statement corrected; 31% is the loss over all 16 sends in 8 pairs, not over sends to departed peers
