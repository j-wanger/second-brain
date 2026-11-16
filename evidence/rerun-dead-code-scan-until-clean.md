---
name: Re-run dead-code analysis after each removal until clean
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Each removal exposes more dead code, so re-run the reachability analysis after every removal until it reports nothing; one file went from 565 to 191 lines as unused exports cascaded.

## Sources
- notes/items/gitnation-com-contents-dead-code-shouldnt-exist-how-we-removed-28k-lines-of-code.md: Sentry's iteration with Knip

## History
- 2026-11-16 b39: created from the Sentry dead-code talk
