---
name: A model-calling command cost 53 times its estimate
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
A brainstorm command estimated at $0.96 cost $50.71 on a large memory store: a sampler returned 1,985 pages instead of 12, the judge prompt reached 2,989,338 tokens against a 1M limit, and zero ideas reached the user.

## Sources
- sources/repos/garrytan__gbrain.md: docs/incidents/2026-05-20-lsd-cost-explosion.md; one incident; caps and chunking shipped afterward

## History
- 2026-11-17 b126: created from the gbrain repo study
