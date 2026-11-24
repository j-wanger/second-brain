---
url: https://research.google/blog/generative-ui-a-rich-custom-visual-interactive-user-experience-for-any-prompt/
title: "Generative UI: A rich, custom, visual interactive user experience for any prompt"
publisher: "Google Research"
published: "2025-11-18"
fetched: 2026-11-24
source_type: engineering-blog
area: agentic-ui
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: Generative UI: A rich, custom, visual interactive user experience for any prompt (Google Research, 2025-11-18).

## Items

### 1. finding: Google's raters ranked generative UI close behind the top output method and well above text and markdown LLM output, but the evaluation ignored generation speed, which can take a minute or more.
url: https://research.google/blog/generative-ui-a-rich-custom-visual-interactive-user-experience-for-any-prompt/
> These were followed closely by the results from our generative UI implementation, with a substantial gap from all other output methods.
> This evaluation did not take into account generation speed.
> our current implementation can sometimes take a minute or more to generate results
> the performance of generative UI strongly depends on the performance of the underlying model
limits: No numbers or rater-pool details in the post; speed excluded by design; vendor evaluation of its own product.
decision: new: Render a generated interface only when the answer is structured or interactive and the user can wait; keep text for simple answers. (condition): Preference for generated UI is measured with latency removed; the trade-off against waiting must be decided separately.
