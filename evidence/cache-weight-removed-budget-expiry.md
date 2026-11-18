---
name: Weighting cache hits at 0.1 ended budget expiry on long traces
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
With cache hits billed at about a tenth, counting them at weight 1.0 exhausted long sessions before uncached work reached the cap; weight 0.1 removed budget expiry on the long-trace corpora at no cost and was cost-neutral on the others.

## Sources
- sources/repos/rsanayei__Sauron.md: docs/configuration.md; one flagship model behind a proxy; corpus sizes not given

## History
- 2026-11-18 b153: created from the Sauron repo study
