---
repo: ZJU-ACES-ISE__chatunitest-core
url: https://github.com/ZJU-ACES-ISE/chatunitest-core
commit: 513056beadebee0571c0615e3b13bc84bce65179
studied: 2026-11-16
files_read: [README.md, FAQ.md, docs/Intro_en.md, docs/survey/README.md, src/main/resources/prompt/repair.ftl, src/main/java/zju/cst/aces/runner/MethodRunner.java, src/main/java/zju/cst/aces/runner/AbstractRunner.java, src/main/java/zju/cst/aces/api/phase/PhaseImpl.java, src/main/java/zju/cst/aces/api/phase/step/TestGeneration.java, src/main/java/zju/cst/aces/api/phase/step/Validation.java, src/main/java/zju/cst/aces/api/impl/PromptConstructorImpl.java, src/main/java/zju/cst/aces/api/impl/RepairImpl.java, src/main/java/zju/cst/aces/api/config/Config.java, src/main/java/zju/cst/aces/prompt/PromptGenerator.java, src/main/java/zju/cst/aces/util/TokenCounter.java, src/main/java/zju/cst/aces/util/TestProcessor.java, src/main/java/zju/cst/aces/api/impl/obfuscator/Obfuscator.java]
---
Core library of ChatUniTest, an LLM-based Java unit-test generator built as a generate-validate-repair loop, with pluggable phases reproducing several published test-generation methods.

## Items

### 1. technique: Generate-validate-repair loop: generate a test, compile and run it, feed compiler/runtime errors back for repair, up to maxRounds (default 5) rounds per attempt, with testNumber (default 5) independent attempts per method.
file: `docs/Intro_en.md`
> If they are not correct, let ChatGPT fix
> the test cases according to the error information of the compiler, and iterate in this way until the test cases are
> correctly executed or the maximum number of iterations is reached.
file: `src/main/java/zju/cst/aces/runner/MethodRunner.java`
>         for (int rounds = 1; rounds < config.getMaxRounds(); rounds++) {
file: `src/main/java/zju/cst/aces/api/config/Config.java`
>         public int testNumber = 5;
>         public int maxRounds = 5;

### 2. technique: Repair prompts budget the error text: error lines are added one by one while they fit max(maxPromptTokens minus the tokens of test+context, minErrorTokens); maxPromptTokens defaults to 2/3 of the model context.
file: `src/main/java/zju/cst/aces/prompt/PromptGenerator.java`
>         int allowedTokens = Math.max(config.getMaxPromptTokens() - promptTokens, config.getMinErrorTokens());
>         TestMessage errorMsg = promptInfo.getErrorMsg();
>         String processedErrorMsg = "";
>         for (String error : errorMsg.getErrorMessage()) {
>             if (TokenCounter.countToken(processedErrorMsg + error + "\n") <= allowedTokens) {
file: `src/main/java/zju/cst/aces/api/config/Config.java`
>             this.maxPromptTokens = this.model.getDefaultConfig().getContextLength() * 2 / 3;

### 3. technique: Runtime errors are reduced to one line per stack frame inside the generated test class (test name, line number, exception), so the repair prompt carries locations rather than full stack traces.
file: `src/main/java/zju/cst/aces/runner/AbstractRunner.java`
>                 if (st.getClassName().contains(matchName)) {
>                     errors.add("Error in " + failure.getTestIdentifier().getLegacyReportingName()
>                             + ": line " + st.getLineNumber() + " : "
>                             + failure.getException().toString());

### 4. technique: Cheap deterministic fixes run before any LLM repair: rename the test class, fix the package and imports from the parsed source; a bare test method in the response is wrapped in a generated class skeleton.
file: `src/main/java/zju/cst/aces/api/impl/RepairImpl.java`
>         code = changeTestName(code, promptConstructorImpl.getTestName());
>         code = repairPackage(code, promptConstructorImpl.getPromptInfo().getClassInfo().getPackageName());
>         code = repairImports(code, promptConstructorImpl.getPromptInfo().getClassInfo().getImports());
file: `src/main/java/zju/cst/aces/api/phase/step/TestGeneration.java`
>         if (CodeExtractor.isTestMethod(code)) {
>             TestSkeleton skeleton = new TestSkeleton(promptInfo); // test skeleton to wrap a test method
>             code = skeleton.build(code);

### 5. technique: Partial salvage: when some generated test methods fail at runtime, the failing methods are deleted, the rest recompiled and rerun, and the surviving subset kept; assertion-only failures are left for repair unless pruning is enabled.
file: `src/main/java/zju/cst/aces/runner/AbstractRunner.java`
>             if (config.isEnablePrune() || !isOnlyAssertionError(errors)) {
>                 String testProcessed = testProcessor.removeErrorTest(promptInfo, summary);

### 6. technique: Context is assembled from static dependency analysis: the focal method's source, class fields and constructors, only those same-class methods it invokes, and dependency classes followed to a configurable depth.
file: `src/main/java/zju/cst/aces/runner/AbstractRunner.java`
>                     // only add the methods in focal class that are invoked
>                     otherBriefMethods.add(otherMethodInfo.brief);
file: `src/main/java/zju/cst/aces/runner/AbstractRunner.java`
>             addMethodDepsByDepth(config, depClassName, depMethods, promptInfo, config.getDependencyDepth());

### 7. technique: Optional obfuscation of project identifiers (selected Maven group IDs) in context, test and error text before the prompt is sent; the model's output is de-obfuscated afterwards.
file: `src/main/java/zju/cst/aces/api/phase/step/TestGeneration.java`
>             obfuscator.obfuscatePromptInfo(obfuscatedPromptInfo);
>             prompt = promptGenerator.generateMessages(obfuscatedPromptInfo,config.getPhaseType());
>             code = generateTest(prompt, record);
file: `src/main/java/zju/cst/aces/api/phase/step/TestGeneration.java`
>             code = obfuscator.deobfuscateJava(code);

### 8. instance: A verifier hole: when test execution times out the run is counted as a success and the method skipped, so success rates include unverified tests. (unmeasured)
file: `src/main/java/zju/cst/aces/runner/AbstractRunner.java`
>         if(summary==null){
>             config.getLogger().warn("Test for method < " + promptInfo.getMethodInfo().getMethodName() + " > execution timeout round ");
>             return true;//如果超时了直接当做成功跳过这个方法

### 9. technique: ChatUniTest's ChatTester runner makes a separate model call for the focal method's intention, inserts it into the generation prompt, then repairs in rounds; a stop after 3 non-improving refinements is coded but may never fire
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
