---
name: A test regenerates code in its own file and fails once
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
A test reads its own source, regenerates the code between region markers, writes the file only when the text differs, and then fails, so the next run passes with the fresh code committed.

## Sources
- notes/items/matklad-github-io-2022-03-26-self-modifying-code-html.md: matklad's sourcegen test, shipped in rust-analyzer as try_ensure_file_contents; freshness is enforced only when tests run, and a write on CI is lost

## History
- 2026-11-16 b39: created from matklad's self-modifying code post
