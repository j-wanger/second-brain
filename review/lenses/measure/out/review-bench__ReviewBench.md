---
repo: review-bench__ReviewBench
lens: measure
docs_read: [docs/METHODOLOGY.md, README.md]
---
## Items

### finding: The LLM severity classifier underrates against human labels: where they disagreed, humans rated an issue more severe roughly nine times as often as less severe (98.7% within one level, 62.9% exact).
file: `docs/METHODOLOGY.md`
> - **Severity: 98.7% within one level and 62.9% exact** on the three-point
>   scale. The disagreements show that the golden set is conservative: humans
>   rated an issue more severe roughly nine times as often as they rated it
>   less severe.
limits: Claude Sonnet 4.6 classifier for initial corpus labels, later updated to Sonnet 5; disagreement counts not given; three-point severity scale; human audit by the authors' working group.
