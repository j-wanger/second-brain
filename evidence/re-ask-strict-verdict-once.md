---
name: Keep the verdict grammar strict and re-ask once with the exact required line
status: dropped
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
When a reviewer's verdict does not parse, keep the grammar strict and send one corrective prompt with the exact required line to the same session, instead of growing a tolerant parser.

## Sources
- notes/items/simonwillison-net-2026-oct-13-geoffrey-huntley.md: the note's proposal; whether the session can be continued cheaply is unverified

## History
- 2026-11-16 b61: created from Willison's quote of Geoffrey Huntley
- 2026-11-16 f-b61: dropped (verifier b61, log 9481): a strict-text re-ask does not carry out answers-code-reads-go-through-typed-tools, and bounded-correction-rounds already states the same-session bounded correction; the Sources line moved there
