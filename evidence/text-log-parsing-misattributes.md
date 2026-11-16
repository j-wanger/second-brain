---
name: Parsing text logs misattributes failures
aliases: [key on structured results]
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
In a flake triage tool, both long-open misattribution bugs came from parsing text logs to name the failing test: one posted to the wrong package's issue, the other matched a killed test to an empty test name.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: Go issues 60295 and 61070, open since 2023

## History
- 2026-11-16 b8: created from Go's watchflakes
