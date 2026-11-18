---
name: Deny sensitive paths on every file and shell tool, from merged ignore files
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
A pre-tool hook on read, edit, write and shell tools denies paths matching merged AI-ignore files from several tools or default patterns, with regex heuristics for shell pipelines such as find .env piped to xargs cat.

## Sources
- sources/repos/carlrannaberg__claudekit.md: cli/hooks/file-guard; heuristic for pipelines, unmeasured

## History
- 2026-11-17 b117: created from the claudekit repo study
