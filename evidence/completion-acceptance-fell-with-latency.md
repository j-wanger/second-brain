---
name: In Meta's CodeCompose deployment, developers accepted fewer code completions as latency rose
kind: finding
attached_to:
  - {to: deliver-before-the-human-acts, as: evidence+}
---
In Meta's CodeCompose code-completion deployment, developers were fine with suggestions appearing within 300ms - 500ms and certainly not beyond 1s, and the acceptance rate went down when end-to-end latency went up.

## Sources
- sources/web/arxiv-2305-12050.md: Murali et al., FSE 2024; inline code completion, not agents; the latency-acceptance relation is stated with no curve or numbers; the thresholds come from developer feedback

## History
- 2026-11-24 b183: created; evidence+ on deliver-before-the-human-acts: acceptance fell as suggestions took longer to arrive, with a stated wait limit near 1s
