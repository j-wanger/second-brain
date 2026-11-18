---
name: "Judge a harness change on weaker models too"
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Judge a tool or harness change on the weaker ones too. A frontier model absorbs sloppy tools and shows parity, while a weaker one shows the change's effect.

## Sources
- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's eval READMEs pick a frontier and a weaker model on purpose and state that weak or mid models are the signal for schema and read-tool changes
- sources/repos/codescene-oss__codescene-mcp-server.md: the vendor reports older models often struggle with the server's usage constraints while frontier models adhere far better (unmeasured)

## History
- 2026-11-18 c: demoted from idea judge-harness-changes-on-weaker-models: "Judge a tool or harness change on the weaker ones too" is select-changes-with-the-deployed-agent ("confirm changes by that agent's own runs, not a stronger model") applied to multi-model harnesses.
