---
name: Put the acceptance rule in a cached result's key
aliases: [strictness as cache input, green after re-run kept apart]
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Make the rule a pass was judged under part of the cached result's key, and store "green after re-run" apart from "green", so a pass under a lenient rule never satisfies a stricter one later.

## Sources
- notes/items/gh-gradle-test-retry-gradle-plugin.md: Gradle makes failOnPassedAfterRetry a cache input but not the retry counts; issue #113 gives the reason

## History
- 2026-11-16 b9: created from the Gradle test-retry plugin
