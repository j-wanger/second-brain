---
name: Obfuscate project identifiers in the prompt, restore them in the output
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Before sending a prompt, replace selected project identifiers in the context, test and error text with obfuscated names; de-obfuscate the model's output afterwards.

## Sources
- sources/repos/ZJU-ACES-ISE__chatunitest-core.md: Obfuscator.java and TestGeneration.java, optional, over chosen Maven group IDs; unmeasured

## History
- 2026-11-17 b109: created from the chatunitest-core repo study
