---
repo: autofix-ci__action
url: https://github.com/autofix-ci/action
commit: c5b2d67aa2274e7b5a18224e8171550871fc7e4a
studied: 2026-11-16
files_read: [README.md, action.yml, SECURITY.md, CHANGELOG.md, index.ts, .github/workflows/autofix.yml]
---
A GitHub Action that collects the working-tree changes left by formatters/linters in a CI job and hands them to an external service that commits the fix to the PR; the action itself never pushes.

## Items

### 1. technique: Privilege split for untrusted code that proposes edits: the CI job only packages changed files as an artifact and pings a service, which does the write; edits to .github are refused (checked client-side for UX, enforced server-side per comment).
file: `index.ts`
> // UX: Already check here if we have forbidden files.
> // This is truly enforced on the server, but this way we can give a better error message.
> if (changes.some((path) => path.includes(".github"))) {
>     throw "The autofix.ci action is not allowed to modify the .github directory.";
> }
file: `index.ts`
>         await client.uploadArtifact("autofix.ci", [filename], ".", {
>             retentionDays: 1
>         });
