---
name: Each policy rule carries example commands checked at load
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Put match and not_match example commands inside each command-policy rule and check them when the rules load, so a wrong pattern fails before it takes effect. Each rule is checked alone, so rule interactions still need a whole-policy case table.

## Sources
- notes/items/learn-chatgpt-com-docs-agent-configuration-rules.md: Codex prefix_rule "inline unit tests" (execpolicy parser.rs, rule.rs); a match example never checks the decision; prefix rules cannot express guards such as rm outside the working directory, which stay in code with ordinary tests
- sources/repos/openai__codex.md: codex-rs/execpolicy/README.md: ordered prefix rules decide allow, prompt or forbidden, with a justification naming an alternative when forbidden (unmeasured)

## History
- 2026-11-17 b83: created from the Codex rules docs and code
- 2026-11-18 b146: Sources line from the OpenAI Codex repo study
