---
name: A library's README stated a retry window sixty times shorter than its code
kind: finding
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: evidence+}
---
A file-system library's README says its rename retry lasts up to one second, while the code allows 60 seconds: the documentation drifted from the code it describes.

## Sources
- notes/items/gh-isaacs-node-graceful-fs-blob-main-polyfills-js.md: graceful-fs README against polyfills.js, read 2026-11-09

## History
- 2026-11-17 b82: created from the graceful-fs rename polyfill study
