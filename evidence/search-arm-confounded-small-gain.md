---
name: A code-search arm that also removed local source gained little
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Over 370 paired tasks, an arm that added code-search tools and also removed the local source raised mean reward by 0.035 (95% interval 0.013 to 0.058); its post headlined a single task.

## Sources
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: CodeScaleBench technical report 11.3-11.4; one harness and model; the vendor post's numbers do not match its own report

## History
- 2026-11-16 b63: created from Sourcegraph's large-codebase post
- 2026-11-18 b157: Sources line from the CodeScaleBench repo study; statement unchanged
- 2026-11-18 f-b157: verifier b157 (log 20879): CodeScaleBench repo line removed: the blog-note line already cites the same technical report sections and the same +0.0349 result; the removed line's limits (Haiku 4.5 only, only the search arm got a tool-guidance preamble, tasks partly picked by expected benefit) remain in the source note; statement unchanged
