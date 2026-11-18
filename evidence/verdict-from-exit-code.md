---
name: Take the verdict from exit codes, show the reader only the head
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Take pass or fail from each check's exit code, and give the reader only the first output lines plus a count, so cut or overlong output cannot change the verdict.

## Sources
- notes/items/nodejs-org-api-process-html-a-note-on-process-io.md: proposed for checks run when a builder stops; makes truncation harmless with no script change
- notes/items/git-scm-com-docs-git-merge-tree.md: the tool's docs say to judge a merge's cleanliness by exit status (0 clean, 1 conflict, other failure), never by scanning the printed tree or file list
- notes/items/gh-betterleaks-betterleaks-issues-347.md: parsing log text to tell outcomes apart is an unstable contract; exit codes or a structured report state are the contract
- notes/items/gh-deepsoftwareanalytics-swe-factory.md: the note's rule: never grade from a marker in stdout, which the code under test can print; take the exit status from the process or container
- sources/repos/sydches__yuj.md: passing lines become a neutral count; exit status owns the verdict

## History
- 2026-11-16 b10: created from the Node process I/O docs
- 2026-11-16 b11: Sources line from the git merge-tree study
- 2026-11-16 b44: Sources line added from betterleaks issue 347
- 2026-11-16 b68: Sources line from SWE-Factory
- 2026-11-18 b158: Sources line from the Yuj repo study; statement unchanged
