---
name: A child that exits right after printing loses output past the pipe size
aliases: [stdout cut at process exit]
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A child writing past the pipe size then calling exit delivered exactly 65,536 bytes in 20 of 20 runs at 128 KiB to 4 MiB; 16 KiB and 64 KiB arrived whole, and setting the exit code instead delivered everything.

## Sources
- notes/items/nodejs-org-api-process-html-a-note-on-process-io.md: one Mac, Node 22.22.2; Linux inferred, Windows not run (inferred from source to block, not lose); a grader printing a JSON result and exiting would lose results over 64 KiB every time while its exit code stays right

## History
- 2026-11-16 b10: created from the Node process I/O docs
