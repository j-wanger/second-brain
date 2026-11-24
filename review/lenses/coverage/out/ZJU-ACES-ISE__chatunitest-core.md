---
repo: ZJU-ACES-ISE__chatunitest-core
lens: coverage
---
## Items

### technique: ChatUniTest's ChatTester runner makes a separate model call for the focal method's intention, inserts it into the generation prompt, then repairs in rounds; a stop after 3 non-improving refinements is coded but may never fire
file: `src/main/java/zju/cst/aces/runner/solution_runner/ChatTesterRunner.java`
>     /**
>      * Main process of CHATTESTER, including:
>      * 1. Generate intention for focal method, then
>      * 2. Use intention and focal context to generate test, and
>      * 3. Iteratively repair the test until it passes.
>      * @param num
>      * @return If the generation process is successful
>      */
file: `src/main/java/zju/cst/aces/runner/solution_runner/ChatTesterRunner.java`
>             } else if (promptInfo.getErrorMsg() != null) {
>                 assert(!promptInfo.getErrorMsg().getErrorMessage().isEmpty());
>                 if (promptInfo.getErrorMsg().getErrorMessage().size() >= errorNum) { //todo 这里errorNum为int max,基本触发不了吧
>                     invalidRefinementCount++;
>                     if (invalidRefinementCount >= 3) {
>                          config.getLogger().info("Exceeding maximum invalid refinement count, break.");
>                         break;
>                     }
>                 }
decision: verification/9 (mechanism): Shows the pipeline's intent-summary stage and repair loop as separate calls in a shipped tool, matching the Default's 'pipeline, not one prompt'.
