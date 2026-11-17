---
name: Known issues that pass the gate piled up
status: dropped
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
In one large repository where a matched known issue lets the merge gate pass, 321 known issues stood open of 2,389 in total.

## Sources
- notes/items/gh-dotnet-arcade-blob-main-documentation-build-20analysis-knownissues-md.md: dotnet/runtime, gh search on 2026-11-09; the guide then says to disable the test

## History
- 2026-11-16 b45: created from dotnet Build Analysis Known Issues
- 2026-11-16 f-b45: dropped (verifier b45, log 6537): a one-day count with most entries closed and no age data shows no staleness or pile-up
