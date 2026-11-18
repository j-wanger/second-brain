---
name: Plain usage lines were the cheapest way to describe commands
kind: finding
attached_to:
  - {to: represent-prompt-data-for-the-model, as: evidence+}
---
For one real CLI's command set, token cost relative to plain usage lines was 1.5× as a markdown table, 1.6× as TypeScript types, 2.8× as JSON Schema and 4.7× as OpenAPI.

## Sources
- sources/repos/nicobailon__skill-diet.md: README.md; one command set; tokenizer not stated; effect on agent accuracy not measured

## History
- 2026-11-18 b144: created from the skill-diet repo
