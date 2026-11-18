---
name: Let the agent run hidden tests it cannot read, with name-only results
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Keep hidden test sources root-only and let the agent run them through a setuid wrapper; a reporter prints only test names and pass or fail, and reports, which leak spec details, are forced into a root-only directory.

## Sources
- sources/repos/yanuoma__b2t.md: tasks/ui/docker/wild-test.go and minimal-reporter.ts; the wrapper forwards caller arguments as-is, so name-only output rests on the reporter setting, not the wrapper (unmeasured)

## History
- 2026-11-18 b164: created from the Building to the Test artifact repo
