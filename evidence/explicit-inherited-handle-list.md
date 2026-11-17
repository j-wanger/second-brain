---
name: Pass an explicit list of handles a spawned child may inherit
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
On Windows, spawn with PROC_THREAD_ATTRIBUTE_HANDLE_LIST so a child inherits only its own pipe ends, and concurrent launches cannot inherit each other's; put the list in the shared spawn layer.

## Sources
- notes/items/devblogs-microsoft-com-oldnewthing-20131018-00-p-2893.md: Chen's fix for Vista and later; libuv PR 5100 put a handle list into uv_spawn in 2026, closing an issue open since 2017; before Vista the only fix was to serialize launches

## History
- 2026-11-17 b77: created from Raymond Chen's post on redirected handles that won't close
