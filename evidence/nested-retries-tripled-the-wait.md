---
name: Per-entry retry loops made one retry wait three times its delay
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Async fs.rm gives every child entry its own retry loop with linear backoff, so maxRetries 1 with retryDelay 5000 took about 15 s, not 5 s. A retry count times its delay is not a time bound.

## Sources
- notes/items/nodejs-org-api-fs-html-fsrmpath-options-callback.md: observed in Node issue 64016 as the note reports it; the per-entry structure read in lib/internal/fs/rimraf.js

## History
- 2026-11-17 b78: created from the Node fs.rm docs study
