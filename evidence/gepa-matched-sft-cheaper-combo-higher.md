---
name: On one extraction benchmark subset with gpt-4.1, prompt optimization matched fine-tuning cheaper, and both together scored 2.7% over fine-tuning alone
kind: finding
attached_to:
  - {to: optimize-scaffold-and-weights-together, as: evidence+}
---
With gpt-4.1 on a subset of one information-extraction benchmark, GEPA prompt optimization gained +2.1 points against +1.9 for SFT, at ~20% lower serving cost; GEPA combined with SFT performed 2.7% over SFT alone.

## Sources
- sources/web/databricks-com-blog-building-state-art-enterprise-agents-90x-cheaper-automated-p.md: Databricks AI Research blog; one model, no trial counts or intervals; SFT serving cost estimated from published pricing; the combination is compared with SFT alone, not with GEPA alone

## History
- 2026-11-24 b183: created; evidence+ on optimize-scaffold-and-weights-together, since adding the prompt lever to the weight lever raised the score over weights alone
- 2026-11-24 f-b183: verifier b183: name now gives the comparator (2.7% over fine-tuning alone), since the source compares the combination only with SFT alone, not with prompt optimization alone
