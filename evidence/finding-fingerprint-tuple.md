---
name: Fingerprint a finding by a chosen tuple without line numbers
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Fingerprint each finding so re-runs skip ones already posted and remove ones gone. Hash a chosen tuple (path, rule, message, normalized snippet) without line numbers, since a whole serialization is not canonical and shifted lines would change it.

## Sources
- notes/items/gh-reviewdog-reviewdog.md: the tool hashes its whole serialized finding, stable only for one binary; the tuple is the note's fix
- notes/items/gh-scanaislop-aislop.md: aislop's CI baseline keys rule, file and a hash of the trimmed line text with counts, reports stale entries and prunes them; its hook baseline keyed by line number turns every inserted line into a new finding
- notes/items/gh-aaronontheweb-dotnet-slopwatch.md: Slopwatch hashes rule, path and trimmed snippet with no count, so a second identical violation in a baselined file passes (read from code)
- sources/repos/Aaronontheweb__dotnet-slopwatch.md: BaselineFile.cs hashes rule, path and snippet so only new detections are flagged on legacy code

## History
- 2026-11-16 b14: created from reviewdog
- 2026-11-16 b38: Sources line from aislop
- 2026-11-17 f-b72: verifier b72 (log 11125): Sources line from slopwatch, moved from a bound on checks-judged-by-action; statement unchanged
- 2026-11-17 b86: Sources line from the Slopwatch repo note
