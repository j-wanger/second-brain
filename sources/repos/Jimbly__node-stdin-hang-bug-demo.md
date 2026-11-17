---
repo: Jimbly__node-stdin-hang-bug-demo
url: https://github.com/Jimbly/node-stdin-hang-bug-demo
commit: 3acc0ddc56489ffdab6bd34da353a0df10218a32
studied: 2026-11-16
files_read: [README.md, main.js, middle.js, grandchild1.js, grandchild2.js, package.json]
---
A minimal reproduction of a Windows Node.js bug where a grandchild process hangs opening an inherited stdin pipe while a sibling process is reading from it.

## Nothing general

It is a single platform bug repro with no agent, context, evaluation or safety angle.
