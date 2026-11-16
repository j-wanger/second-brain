---
name: Model-made mutants resemble real bugs but often do not compile
aliases: [LLM versus rule mutants]
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 851 real Java bugs, LLM mutants compiled 68-78% of the time (rule tools 97-100%) and were more often equivalent (3.1-6.3% against 1.0-2.1%), but real-bug tests killed 87-91% of them against 40-67%.

## Sources
- notes/items/arxiv-org-abs-2406-09843.md: Wang et al., older models; equivalent rates rest on 3-6 mutants per sample of 96; of 384 non-compiling mutants most came from missing context or hallucination; LLM survivors sit more in unreached code, rule survivors in unobserved state

## History
- 2026-11-16 b16: created from the LLM-versus-rule mutation study
