---
name: Pass coordinates in the model's own normalized units, with a matching grid
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Normalize every coordinate crossing the tool boundary to 0-1000 per axis, the convention the model emits, rule a grid in the same units on screenshots, and make out-of-range errors explain the convention.

## Sources
- sources/repos/google__gvisor.md: images/systemd-user/gnome-mcp/desktop_mcp.py, written for Qwen-VL models; unmeasured

## History
- 2026-11-17 b129: created from the gVisor repo study
