---
name: In one EHR-agent attack, an LLM-scored memory sanitizer on Gemini-2.0-Flash admitted malicious entries at maximum trust
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
A memory defense module that scored 151 candidate entries with Gemini-2.0-Flash accepted 82 with a perfect trust score of 1.0; 54 of those were confirmed malicious poison queries, so it acted as a confidence filter, not a security filter.

## Sources
- sources/web/arxiv-2601-05504.md: a MIMIC-III EHR agent, one victim and target ID pair; metrics cover only the sanitization layer after an upstream guard agent; a GPT-4o-mini run rejected all 23 of its entries, so the 54 of 82 figure is for the Gemini run only

## History
- 2026-11-24 b184: created; evidence+ on untrusted-input-cannot-choose-actions: a detection-style defense (model-judged trust of content) let well-formed poison through
