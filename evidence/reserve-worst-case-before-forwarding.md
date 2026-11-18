---
name: A metering proxy reserves worst-case cost before forwarding
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Make a metering proxy the only network exit for model calls: strip the harness's credentials and inject the real key, allow only priced models, reserve the worst-case cost before forwarding, and refuse unpriceable requests with HTTP 402.

## Sources
- sources/repos/garrytan__g-harness-evals.md: runner/proxy/metering-proxy.ts

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
