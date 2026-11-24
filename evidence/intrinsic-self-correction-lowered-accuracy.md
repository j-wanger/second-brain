---
name: On 2023 models and reasoning QA benchmarks, self-correction without external feedback lowered accuracy; earlier gains stopped the loop on correct labels
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
With single-turn self-critique prompts and no external feedback, accuracy dropped for all models (GPT-3.5, GPT-4, GPT-4-Turbo, Llama-2) across all reasoning benchmarks tested; earlier reported gains used oracle labels to decide when to stop self-correcting.

## Sources
- sources/web/arxiv-2310-01798.md: GSM8K, CommonSenseQA and HotpotQA, not tool-using agents; the model more often changed a correct answer to an incorrect one; reasoning models may behave differently

## History
- 2026-11-24 b185: created from "Large Language Models Cannot Self-Correct Reasoning Yet"
