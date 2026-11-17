---
name: A benchmark's own harness leaked hidden code and ran a verifier that did nothing
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
  - {to: check-the-scoring-instrument, as: evidence+}
---
Building a code-search benchmark, the authors found the agent recovering truncated files with git show HEAD:, vendor names leaking into baseline prompts, and a verifier silently running nothing because of a make target name clash.

## Sources
- notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: CodeScaleBench reports, as read by the note

## History
- 2026-11-16 b63: created from Sourcegraph's large-codebase post
