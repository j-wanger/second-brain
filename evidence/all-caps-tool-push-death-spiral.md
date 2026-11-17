---
name: All-caps wording forced tool use and a retry death spiral
kind: finding
attached_to:
  - {to: instruction-fights-the-weights, as: evidence+}
  - {to: tool-interface-is-context, as: evidence+}
---
Soft wording got little use of an offered tool; all-caps wording got over 90% use but agents retried a broken tool until context ran out, scoring 0 where the baseline scored 1.

## Sources
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: the March CodeScaleBench post, preamble versions V1-V5; what finally worked was removing the local code

## History
- 2026-11-16 b63: created from Sourcegraph's large-codebase post
