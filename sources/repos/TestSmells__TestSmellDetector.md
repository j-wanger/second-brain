---
repo: TestSmells__TestSmellDetector
url: https://github.com/TestSmells/TestSmellDetector
commit: e89ce1a28d56db314d159e8957591aef6002173d
studied: 2026-11-16
files_read: [README.md, TestSmellExamples.md, src/main/java/testsmell/smell/UnknownTest.java, src/main/java/testsmell/DetectionThresholds.java]
---
A Java static-analysis tool that parses JUnit test files and flags test smells (assertion roulette, empty test, tests without assertions, sleepy tests) against configurable thresholds.

## Nothing general
It is a generic test-code-quality detector with no agent angle; it could be reused to screen agent-written tests for assertion-free tests, but the repo itself makes no such claim or measurement.
