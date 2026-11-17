---
name: Lint test files for tests that pass without checking anything
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: obligations-before-prohibitions, as: technique}
---
Before running tests, lint them statically for oracle defects: no reachable assertion, assertions under conditionals or catch, matchers referenced but never called, unawaited async assertions, and duplicate titles in one scope.

## Sources
- notes/items/gh-jest-community-eslint-plugin-jest.md: eslint-plugin-jest core rules; the duplicate-title check is literal, and about half the plugin's rules are style
- notes/items/gh-jest-community-eslint-plugin-jest.md: expect-expect is a reachability check: each test starts unchecked, is cleared when an assertion call matching configurable globs is found inside it, following helpers, and the rest are reported at program exit
- notes/items/gh-jest-community-eslint-plugin-jest.md: no-conditional-expect flags assertions inside if, switch, catch, ternaries or logical operators, since a conditional assertion can be skipped and the test pass on the wrong path
- notes/items/arxiv-org-abs-2412-14308.md: RLSQM's analyzer walks each test's syntax tree and counts asserts, trivially true asserts, calls to the focal method, duplicate consecutive asserts, and if/try logic in the test
- notes/items/gh-vitest-dev-eslint-plugin-vitest.md: Vitest port of these rules
- +1 more like these: notes/items/gh-mskelton-eslint-plugin-playwright.md (Playwright port of the same rule set)
- sources/repos/T90REAL__PROBE.md: a passing generated test is sent back for repair when static checks find pytest.skip, three or more assume() calls or a broad try/except, since it may assert nothing

## History
- 2026-11-16 b54: created from eslint-plugin-jest
- 2026-11-16 b70: Sources line added, from RLSQM
- 2026-11-17 b73: Sources line from the eslint-plugin-vitest repo study
- 2026-11-17 f-b71: verifier b71 (log 11021): Sources line from eslint-plugin-playwright, moved from obligations-before-prohibitions
- 2026-11-17 f-b105: Sources line from the PROBE repo study, moved from obligations-before-prohibitions (verifier b105, log 15108)
