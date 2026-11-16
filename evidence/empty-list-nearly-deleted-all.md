---
name: An empty file list nearly made a generator delete everything
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
In 2018, an empty file list passed to a changelog generator's remove-all step would have deleted everything.

## Sources
- notes/items/docs-gitlab-com-development-changelog.md: GitLab, 2018; a single incident, no counts

## History
- 2026-11-16 b35: created from GitLab's changelog docs
- 2026-11-16 f-b35: 'the fix guards the empty case' dropped (verifier b35, log 4746): the note gives guarding the empty case only as its own advice, not as the incident's outcome
