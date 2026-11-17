---
name: Rank file pairs by winnowed structural fingerprints
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Hash k-grams of syntax-tree tokens with a rolling hash, keep the minimum per window, drop fingerprints from a template or shared by too many files, and rank file pairs by covered overlap for a person to read.

## Sources
- notes/items/gh-dodona-edu-dolos.md: Dolos (k=23, window 17, ignore file, -m and -M caps, pair.ts); per-side covered columns give containment, which the note infers finds a small copied helper better than symmetric similarity; read, not run

## History
- 2026-11-17 b82: created from the Dolos repo study
