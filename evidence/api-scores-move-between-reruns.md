---
name: API benchmark scores move between identical reruns
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
No setting made every API model deterministic; only a local Llama-3 7B with a seed was. Temperature 0 with a seed rarely needed more than three repeats; on 100 questions, two models with defaults stayed noisy after 30.

## Sources
- notes/items/arxiv-org-abs-2410-03492.md: Blackwell et al., six models, single calls with one-word answers on 100 and 5,760 items; does not transfer to multi-step agents; cloud nondeterminism attributed to distributed execution, untested
- notes/items/arxiv-org-abs-2404-09952.md: LLMorpheus: mixtral, llama-3.3 and gpt-4o-mini produced different mutants between runs at temperature 0
- notes/items/gh-neu-se-llmorpheus.md: repo README admits runs vary despite temperature 0 and a request cache

## History
- 2026-11-16 b16: created from the benchmark-nondeterminism study
- 2026-11-16 b25: Sources line from LLMorpheus
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
