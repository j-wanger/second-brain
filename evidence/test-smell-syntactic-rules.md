---
name: Flag test smells with one-line syntactic rules
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Walk each test's AST with one-line rules per smell, such as Unknown Test (no assertion), Conditional Test Logic, Sleepy Test and Redundant Assertion, with severity thresholds: Eager Test 4, Assertion Roulette 3, Verbose Test 13, others 0.

## Sources
- notes/items/testsmells-org.md: 19 smells on the site, 21 classes in tsDetect; thresholds from DetectionThresholds.java

## History
- 2026-11-16 b58: created from the testsmells.org catalogue and tsDetect
