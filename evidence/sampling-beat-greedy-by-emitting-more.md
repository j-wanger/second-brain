---
name: Sampling beat greedy decoding for a small search agent, mainly by emitting more
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
For a 7B search agent, one draw at temperature 0.9 found the right files at 0.3058 against 0.1104 greedy (2.65x), mostly by raising the handoff emission rate from 0.213 to 0.718, while recall per handoff fell from 0.517 to 0.426.

## Sources
- sources/repos/TransformerOptimus__superscout.md: SuperScout training section, 450-task held-out exam, single draw; the runs are not in the release

## History
- 2026-11-17 b107: created from the SuperScout repo study
