---
name: Cutting 17 tools to 2 on the same model sped up a SQL agent
kind: finding
attached_to:
  - {to: scaffolding-expires-with-the-model, as: evidence+}
---
Same model: cutting a text-to-SQL agent from 17 tools to bash plus SQL moved 5 queries from 4/5 to 5/5 success, mean time 274.8 s to 77.4 s, 37% fewer tokens. One run each: sign test p = 1.0.

## Sources
- notes/items/vercel-com-blog-we-removed-80-percent-of-our-agents-tools.md: vendor post; queries, grader and repeats unnamed, so one discordant query out of five

## History
- 2026-11-16 b12: created from Vercel's tool-removal post
