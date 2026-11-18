---
name: A fine-tuned open model with search tools neared a frontier model's localization at lower cost
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With the same localization tools, a fine-tuned Qwen2.5-Coder-32B reached near-Claude-3.5 accuracy at about 86% lower cost.

## Sources
- notes/items/gh-gersteinlab-locagent.md: the paper abstract, as cited by the repo note
- notes/items/arxiv-org-abs-2503-09089.md: cost per example $0.66 with Claude-3.5 against $0.09 with the fine-tuned 32B model; downstream Pass@10 rose from 33.6 to 37.6
- sources/repos/gersteinlab__LocAgent.md: the README abstract: up to 92.7% file-level accuracy and 12% better Pass@10 issue resolution; no sample size or seeds

## History
- 2026-11-16 b66: created from the LocAgent repo study
- 2026-11-16 b66: Sources line from the LocAgent paper
- 2026-11-17 b127: Sources line from the LocAgent repo study; statement unchanged
