---
repo: githubnext__testpilot
url: https://github.com/githubnext/testpilot
commit: a8becb94998343f3a11ad43f7d9a1705f874d50a
studied: 2026-11-16
files_read: [README.md, examples/momentjs_test_generation.md, src/promptCrafting.ts, src/generateTests.ts, src/codex.ts, src/mockModel.ts, src/mochaValidator.ts, benchmark/run.ts]
---
TestPilot is an archived GitHub Next research prototype that generates mocha unit tests for npm package functions with a completion-style LLM, runs each generated test, and refines the prompt when tests fail.

## Items

### 1. technique: Start from a minimal prompt and add context only on demand: refiners each return a new prompt that turns on usage snippets, doc comment or function body, pushed onto a worklist; identical assembled prompts are skipped.
file: `src/promptCrafting.ts`
> export function defaultPromptOptions(): PromptOptions {
>   return {
>     includeSnippets: false,
>     includeDocComment: false,
>     includeFunctionBody: false,
>   };
> }
file: `src/generateTests.ts`
>   private refiners: IPromptRefiner[] = [
>     new SnippetIncluder(),
>     new RetryWithError(),
>     new DocCommentIncluder(),
>     new FunctionBodyIncluder(),
>   ];
file: `src/generateTests.ts`
>         // check whether we've generated this prompt before; if so, record that
>         // fact by updating provenance info and skip it
>         const assembledPrompt = prompt.assemble();
>         const previousPrompt = generatedPrompts.get(assembledPrompt);
>         if (previousPrompt) {
>           previousPrompt.withProvenance(...prompt.provenance);
>           continue;
>         }

### 2. technique: Execution-feedback retry: a failed test is put back into the prompt with its error message as a code comment and a fresh test header; a retry prompt is never retried again, bounding the loop to one repair round.
file: `src/promptCrafting.ts`
>     return (
>       failingTest +
>       "    // the test above fails with the following error:\n" +
>       `    //   ${this.err}\n` +
>       "    // fixed test:\n" +
>       this.testHeader
>     );
file: `src/promptCrafting.ts`
>     if (
>       !(original instanceof RetryPrompt) &&
>       outcome.status === TestStatus.FAILED
>     ) {
>       return [new RetryPrompt(original, completion, outcome.err.message)];
>     }

### 3. technique: Prompt as a code skeleton: imports, commented-out usage snippets, doc comment, signature and body, ending at an open test header so the completion is the test body; brackets are then closed mechanically to get a runnable test.
file: `src/promptCrafting.ts`
>   public assemble(): string {
>     return (
>       this.imports +
>       this.assembleUsageSnippets() +
>       this.docComment +
>       this.signature +
>       this.functionBody +
>       this.suiteHeader +
>       this.testHeader
>     );
>   }
file: `src/promptCrafting.ts`
>     let fixed = closeBrackets(
>       this.imports +
>         (stubOutHeaders
>           ? // stub out suite header and test header so we don't double-count identical tests

### 4. technique: Temperature escalation: sample n completions (default 5, max_tokens 100) at each temperature in a list and stop at the first temperature that yields any passing test.
file: `src/generateTests.ts`
>     for (const temperature of this.temperatures) {
>       let generatedPassingTests = false;
file: `src/generateTests.ts`
>       if (generatedPassingTests) break;
file: `src/codex.ts`
>   max_tokens: 100, // maximum number of tokens to return
>   temperature: 0, // sampling temperature; higher values increase diversity
>   n: 5, // number of completions to return

### 5. technique: Record/replay of model calls for reproducible runs: completions keyed by (prompt, temperature) are reloaded from a previous run; temp-directory paths are scrubbed from errors because feedback prompts embed failure messages that differ per machine.
file: `src/mockModel.ts`
>   private key(prompt: string, temperature: number) {
>     return JSON.stringify([prompt, temperature]);
>   }
file: `src/mochaValidator.ts`
>     error.message = error.message.replace(
>       new RegExp(this.testDir, "g"),
>       "/path/to/test"
>     );
file: `README.md`
> Note that by default replay will fail if any of the prompts are not found in the
> responses file. This typically happens if TestPilot is refining failing tests,
> since in this case the prompt to the model depends on the exact failure message,
> which can be system-specific (e.g., containing local file-system paths), or
> depend on the Node.js version or other factors.
