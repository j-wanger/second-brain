---
name: Degrade images in history to a file and a one-line stub
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Write inline images and other binary blobs in the history to a per-session file and replace each with a one-line text stub giving its MIME type, size and saved path.

## Sources
- sources/repos/google-gemini__gemini-cli.md: blobDegradationProcessor.ts; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
