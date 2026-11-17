---
repo: agentsmd__agents.md
url: https://github.com/agentsmd/agents.md
commit: d001185d792eb6402a58e4cbef1c228b309ec25d
studied: 2026-11-16
files_read: [README.md, AGENTS.md, components/WhySection.tsx, components/FAQSection.tsx, components/HowToUseSection.tsx]
---
The spec site for AGENTS.md, a plain-Markdown, cross-vendor convention for a repository file that gives coding agents project context and instructions. The ideas are stated in the site's copy; no code here implements them, so every item is an instance.

## Items

### 1. instance: Agent-facing context (build steps, tests, conventions) lives in a dedicated, predictable file separate from the human README, so it can be detailed without cluttering human docs. (unmeasured)
file: `components/WhySection.tsx`
> AGENTS.md complements this by containing the extra, sometimes detailed
> context coding agents need: build steps, tests, and conventions that
> might clutter a README or aren&rsquo;t relevant to human contributors.

### 2. instance: Instructions are scoped hierarchically in monorepos: nested files per package, the agent reads the one nearest in the tree and it takes precedence (example given: 88 files in one repo). (unmeasured)
file: `components/HowToUseSection.tsx`
> Place another AGENTS.md inside each package. Agents automatically read the nearest file in the directory tree, so the closest one takes precedence and every subproject can ship tailored instructions. For example, at time of writing the main OpenAI repo has 88 AGENTS.md files.

### 3. instance: Precedence between instruction sources: the closest file wins over farther ones, and explicit user chat prompts override all file instructions. (unmeasured)
file: `components/FAQSection.tsx`
> "The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything.",

### 4. instance: Listing programmatic checks (tests, lint) in the instructions file turns them into a self-verification loop: the agent runs them and fixes failures before finishing. (unmeasured)
file: `components/FAQSection.tsx`
> "Yes—if you list them. The agent will attempt to execute relevant programmatic checks and fix failures before finishing the task.",

### 5. instance: The repo's own agent file forbids a command that would break the interactive session's state (production build disables hot reload), with the reason given, rather than only listing commands to run. (unmeasured)
file: `AGENTS.md`
> * **Do _not_ run `npm run build` inside the agent session.**  Running the production
>   build command switches the `.next` folder to production assets which disables hot
>   reload and can leave the development server in an inconsistent state.  If a
>   production build is required, do it outside of the interactive agent workflow.
