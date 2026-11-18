---
name: Three Terminal-Bench 1.x tasks copied the answer into the agent's image
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
A static scan of all 241 Terminal-Bench 1.x tasks took 0.18 seconds; 3 failed because COPY . /app with no .dockerignore put the reference solution and hidden tests in the agent's image, confirmed by building. No exploitation was shown.

## Sources
- sources/repos/bugyal__skeptic.md: results/terminal-bench-1/2026-09-25; the Harbor format that superseded 1.x keeps solution/ and tests/ out of the build context; a tool bug first reported 21

## History
- 2026-11-17 b117: created from the skeptic repo study
