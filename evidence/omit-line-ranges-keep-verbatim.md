---
name: Omit line ranges with summaries, keep the rest verbatim
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Compress a tool output by omitting line ranges, each shown as one summary line, while kept lines stay verbatim; a header says the output was compressed, and outputs of 512 tokens or fewer are left alone.

## Sources
- notes/items/arxiv-org-abs-2607-02911.md: src/eval/compressing_agent.py, src/config/prompts.py
- sources/repos/TsinghuaISE__CoACT.md: repo prompts.py and output_parser.py; omitted spans become one summary marker each; skip_compression_max_tokens 512

## History
- 2026-11-17 b81: created from CoACT (action-preserving observation compression)
- 2026-11-17 b107: Sources line from the CoACT repo (paper already stored)
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
