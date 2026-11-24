---
repo: scanaislop__aislop
lens: coverage
---
## Items

### technique: aislop's meta-comment lint rule flags comments that reference the build plan, spec, task or ticket, or narrate before/after code state, saying such text belongs in PR descriptions and commit messages, not source
file: `src/engines/ai-slop/meta-comment.ts`
> // References to the AI's own plan/process or to a task/spec/ticket it was working from.
> const PLAN_REFERENCE_RES: RegExp[] = [
> 	// A numbered marker followed by a delimiter is plan narration; a bare numbered step
> 	// mid-sentence is domain usage (a UI wizard), not AI narration.
> 	/^(?:stage|step|phase)\s+\d+\s*[:.\-–—]/i,
> 	/\bstep\s+\d+\s+of\s+the\s+plan\b/i,
> 	/\bas\s+(?:per|requested)\s+(?:the\s+)?(?:requirements?|spec|task|ticket|prompt|instructions?)\b/i,
file: `src/engines/ai-slop/meta-comment.ts`
> 				help: "Remove — references to the build plan or before/after code state belong in PR descriptions and commit messages, not source.",
file: `CHANGELOG.md`
> - **`ai-slop/meta-comment`** only flags leading plan markers, not UI "step N" wizard prose (#153).
decision: verification/8 (mechanism): Checks agent-written repository comments for session traces in code, the check agent-text-stands-alone calls for.
