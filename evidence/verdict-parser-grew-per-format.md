---
name: A judge's free-text verdict parser grew to 730 lines
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
Parsing a judge model's printed verdict across agent engines and output formats grew a parser to 730 lines, one branch per format (markdown bold, several event envelopes, chunks split mid-prefix, newlines inside strings).

## Sources
- notes/items/gh-github-gh-aw.md: parse_threat_detection_results.cjs, measured by the note

## History
- 2026-11-16 b36: created from gh-aw
