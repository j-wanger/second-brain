---
name: "Where a claim spans models, check a harness change on weaker ones too"
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Where the claim covers several models, check a tool or harness change on weaker ones too: a frontier model can absorb sloppy tools and show parity where a weaker one shows an effect. Instruction cuts keep their own agreed check.

## Sources
- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's eval READMEs pick a frontier and a weaker model on purpose and state that weak or mid models are the signal for schema and read-tool changes
- sources/repos/codescene-oss__codescene-mcp-server.md: the vendor reports older models often struggle with the server's usage constraints while frontier models adhere far better (unmeasured)

## History
- 2026-11-18 c: demoted from idea judge-harness-changes-on-weaker-models: "Judge a tool or harness change on the weaker ones too" is select-changes-with-the-deployed-agent ("confirm changes by that agent's own runs, not a stronger model") applied to multi-model harnesses.
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
