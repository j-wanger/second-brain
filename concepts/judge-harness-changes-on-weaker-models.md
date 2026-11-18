---
name: Judge a harness change on weaker models too
aliases: [frontier models mask tool ergonomics, weak models are the signal]
kind: principle
parent: select-changes-with-the-deployed-agent
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a harness change can show parity in a generous setup and its effect only in a hard one; differs: this one varies model strength, that one the context window"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: a harness aid's effect depends on model strength; differs: that one removes aids a stronger model no longer needs, this one picks which models reveal an aid's effect"}
status: dropped
demoted_to: judge-harness-changes-on-weaker-models
---
Applied to a harness that runs on several models: judge a tool or harness change on the weaker ones too. A frontier model absorbs sloppy tools and shows parity, while a weaker one shows the change's effect.

## Implementations
- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's eval READMEs pick a frontier and a weaker model on purpose and state that weak or mid models are the signal for schema and read-tool changes
- sources/repos/codescene-oss__codescene-mcp-server.md: the vendor reports older models often struggle with the server's usage constraints while frontier models adhere far better (unmeasured)

## History
- 2026-11-17 b100: created from the Hermes Agent repo study; a child of select-changes-with-the-deployed-agent that adds which models reveal a harness change
- 2026-11-17 b119: refined with the codescene-mcp-server repo study; statement unchanged
- 2026-11-18 b158: overlaps relation to judge-context-handling-at-tight-windows added; statement unchanged
- 2026-11-18 c: demoted to technique judge-harness-changes-on-weaker-models on select-changes-with-the-deployed-agent: "Judge a tool or harness change on the weaker ones too" is select-changes-with-the-deployed-agent ("confirm changes by that agent's own runs, not a stronger model") applied to multi-model harnesses.
