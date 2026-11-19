---
name: Model judges recognize and favor their own output
aliases: [self-preference bias]
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
  - {to: vary-what-should-not-matter-to-a-judge, as: evidence+}
---
GPT-4 recognized its own summaries 73.5% of the time; fine-tuning raised recognition and self-preference together, without better summaries. Telling the judge which was its own swung its score from 0.73 to 0.32 when labels were swapped.

## Sources
- notes/items/arxiv-org-abs-2404-13076.md: Sections 2-3.5, XSUM and CNN/DailyMail summaries; follow-ups cited in the note find judges also favor similar models, so another model family is a proxy for independence, not a guarantee

## History
- 2026-11-16 b4: created from LLM Evaluators Recognize and Favor Their Own Generations
- 2026-11-19 b168: attached to vary-what-should-not-matter-to-a-judge as evidence+ (promotion pass): a known author moved verdicts
