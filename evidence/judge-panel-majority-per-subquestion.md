---
name: Three judges from different providers vote per yes/no sub-question
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Score each answer with three judges from different providers, each answering yes/no sub-questions, and decide each sub-question by majority over the judges that returned a valid result.

## Sources
- sources/repos/geniesinc__Memora.md: gpt-4.1, claude-haiku-4.5 and gemini-2.5-flash via OpenRouter; the judges share families with the tested models GPT-5.2, Claude Sonnet 4.5 and Gemini 3 Pro (unmeasured)

## History
- 2026-11-17 f-b127: created (verifier b127, log 17674): moved off cross-family-judge-panel, whose statement needs judges outside the tested families and checks every judge row exists, which Memora does not do
