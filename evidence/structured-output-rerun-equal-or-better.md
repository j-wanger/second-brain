---
name: A matched-prompt rerun found structured output equal or better
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
A rerun with matched prompts found structured output equal or better than prose (Last Letter .73 prose, .77 structured), and a flexible regex beat the LLM answer extractor (.61 against .57).

## Sources
- notes/items/arxiv-org-abs-2408-02442.md: dottxt's "Say What You Mean" rerun, Llama-3-8B only; disputed by the original authors
- conflicts with: json-mode-skipped-reasoning

## History
- 2026-11-16 b32: created from "Let Me Speak Freely?"
