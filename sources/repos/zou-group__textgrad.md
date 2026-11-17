---
repo: zou-group__textgrad
url: https://github.com/zou-group/textgrad
commit: 75e912e210864b61999781778cdf756d4468120f
studied: 2026-11-16
files_read: [README.md, textgrad/optimizer/optimizer.py, textgrad/optimizer/optimizer_prompts.py, textgrad/autograd/llm_backward_prompts.py, textgrad/autograd/reduce_prompts.py, textgrad/autograd/llm_ops.py, textgrad/autograd/algebra.py, textgrad/variable.py, evaluation/prompt_optimization.py, evaluation/solution_optimization.py, evaluation/code_optimization/prompts.py, evaluation/code_optimization/leetcode_testtime_with_supervision.py, evaluation/code_optimization/evaluators/py_eval.py, evaluation/code_optimization/README.md, evaluation/results/code_optimization/README.md, evaluation/results/prompt_optimization/README.md, evaluation/results/solution_optimization/README.md, evaluation/results/solution_optimization_mm/README.md, evaluation/results/code_optimization/reflexion/README.md]
---
TextGrad is a PyTorch-like library that optimizes text (prompts, solutions, code) by "backpropagating" natural-language LLM critiques ("textual gradients") through a graph of LLM calls and applying them with an LLM rewriter.

## Items

### 1. technique: Split critique from rewrite: a feedback LLM is forbidden to propose a new version; a separate optimizer LLM applies the feedback, told the feedback may be noisy.
file: `textgrad/autograd/llm_backward_prompts.py`
> "Only provide strategies, explanations, and methods to change in the variable. DO NOT propose a new version of the variable, that will be the job of the optimizer. Your only job is to send feedback and criticism (compute 'gradients'). "
file: `textgrad/autograd/llm_backward_prompts.py`
> "If a variable is already working well (e.g. the objective function is perfect, an evaluation shows the response is accurate), you should not give feedback.\n"
file: `textgrad/optimizer/optimizer_prompts.py`
> "The feedback may be noisy, identify what is important and what is correct. "

### 2. technique: Every optimizable text carries a role description, and feedback is attributed back through each upstream LLM call with the conversation and the downstream use ("chain rule" via prompts).
file: `textgrad/autograd/llm_backward_prompts.py`
> OBJECTIVE_INSTRUCTION_CHAIN = (
file: `textgrad/autograd/llm_backward_prompts.py`
>     "This conversation is part of a larger system. The <LM_OUTPUT> was later used as {response_desc}.\n\n"
file: `textgrad/autograd/llm_backward_prompts.py`
>     "<OBJECTIVE_FUNCTION>Your goal is to give feedback to the variable to address the following feedback on the LM_OUTPUT: {response_gradient} </OBJECTIVE_FUNCTION>\n\n"
file: `textgrad/autograd/llm_backward_prompts.py`
> )

### 3. technique: To save tokens, the variable being critiqued or rewritten is shown only as its first and last 10 words joined by "(...)", while the full conversation is kept as context.
file: `textgrad/variable.py`
> def get_short_value(self, n_words_offset: int=10) -> str:
file: `textgrad/variable.py`
> This is sometimes to save tokens, sometimes to reduce repeating very long variables, such as code or solutions to hard problems.
file: `textgrad/variable.py`
> :param n_words_offset: The number of words to show from the beginning and the end of the value.
file: `textgrad/variable.py`
> :type n_words_offset: int
file: `textgrad/variable.py`
> """
file: `textgrad/variable.py`
> words = self.value.split(" ")
file: `textgrad/variable.py`
> if len(words) <= 2 * n_words_offset:
file: `textgrad/variable.py`
> return self.value
file: `textgrad/variable.py`
> short_value = " ".join(words[:n_words_offset]) + " (...) " + " ".join(words[-n_words_offset:])

### 4. technique: The rewriter must return the new text between <IMPROVED_VARIABLE> tags, which directly replaces the variable; if the tags are missing the step raises an error suggesting a stronger model or less context.
file: `textgrad/optimizer/optimizer_prompts.py`
> "This is very important: You MUST give your response by sending the improved variable between {new_variable_start_tag} {{improved variable}} {new_variable_end_tag} tags. "
file: `textgrad/optimizer/optimizer.py`
> new_value = new_text.split(self.new_variable_tags[0])[1].split(self.new_variable_tags[1])[0].strip()
file: `textgrad/optimizer/optimizer.py`
> raise IndexError(f"TextualGradientDescent optimizer response could not be indexed. This can happen if the optimizer model cannot follow the instructions. You can try using a stronger model, or somehow reducing the context of the optimization. Response: {new_text}")

### 5. technique: Prompt optimization is gated on a validation set: after each update the new prompt is evaluated and reverted to the previous prompt if validation accuracy dropped; minibatches of size 3 are summed (concatenated) into one loss.
file: `evaluation/prompt_optimization.py`
> if val_performance < previous_performance:
file: `evaluation/prompt_optimization.py`
> print(f"rejected prompt: {system_prompt.value}")
file: `evaluation/prompt_optimization.py`
> system_prompt.set_value(previous_prompt)
file: `evaluation/prompt_optimization.py`
> parser.add_argument("--batch_size", type=int, default=3, help="The batch size to use for training.")
file: `textgrad/autograd/algebra.py`
> In TextGrad, sum is simply concatenation of the values of the variables.

### 6. technique: Test-time code optimization uses local unit-test results as the loss input, tells the evaluator the code will face harder hidden tests, and stops early once all local tests pass.
file: `evaluation/code_optimization/prompts.py`
> The code will be tested with harder tests, so do not just check if the code passes the provided tests.
file: `evaluation/code_optimization/prompts.py`
> For each failed unit test case, start analyzing it by saying "The code did not pass this test because...". 
file: `evaluation/code_optimization/leetcode_testtime_with_supervision.py`
> if ((iter != 0) and all(state)):
file: `evaluation/code_optimization/leetcode_testtime_with_supervision.py`
> break

### 7. technique: "Momentum" puts past values of the variable in the update prompt and tells the rewriter that repeated similar feedback means changes were too small; but in code the momentum optimizer's prompt builder has no return, and TGD's gradient_memory text is never placed in any template.
file: `textgrad/optimizer/optimizer_prompts.py`
> "Similar feedbacks across different steps suggests that the modifications to the variable are insufficient." 
file: `textgrad/optimizer/optimizer_prompts.py`
> "If this is the case, please make more significant changes to the variable.\n\n"
file: `textgrad/optimizer/optimizer.py`
> logger.info(f"TextualGradientwithMomentum prompt for update", extra={"prompt": prompt})
file: `textgrad/optimizer/optimizer.py`
> "gradient_memory": grad_memory

### 8. instance: Solution optimization deliberately drives the model to explore, so the final answer is a majority vote over the trajectory of solutions rather than the last iterate (unmeasured).
file: `evaluation/results/solution_optimization/README.md`
> Solution optimization in general depends heavily on the test-time objective. Depending on the test-time objective, e.g. the model can be driven to explore more, which is the approach we took. For this reason, we used majority voting to get the final prediction. There are lots of interesting questions around identifying good test-time training strategies!

### 9. instance: Execution of model-generated code in the evaluator is commented out and raises by default, so users must opt in and are told to use a sandbox (unmeasured).
file: `evaluation/code_optimization/README.md`
> In addition to this, our entire `py_eval.py` and `utils.py` are commented and raise exceptions to prevent running code without the user actually taking
file: `evaluation/code_optimization/evaluators/py_eval.py`
> #         raise Exception("You should remove this and remove the comments, but run at your own risk!!!"

### 10. finding: Textual-gradient optimization results are unstable: code optimization varies with minor code changes even averaged over 5 seeds (also for the Reflexion baseline), and few-example prompt optimization has high variance.
file: `evaluation/code_optimization/README.md`
> Getting stable results from the code optimization task is challenging. Minor changes in the code snippet can lead to different results. We have tried to mitigate this by running the optimization multiple times with different seeds and reporting the average results. 
file: `evaluation/code_optimization/README.md`
> However, the results can still vary. This is true both for TextGrad and for the baseline, [Reflexion](https://github.com/noahshinn/reflexion).
file: `evaluation/code_optimization/README.md`
> We run 5 seeds for both TextGrad and reflexion.
file: `evaluation/results/prompt_optimization/README.md`
> Since we are running prompt optimization with only a handful of examples from the training set, the training procedure has high variance. We believe there are great future research opportunities in this direction to improve stability of the optimization process.
limits: 5 seeds; LeetCode platform timeouts, rate limits and an API that rejects some characters added noise (stripped with a GPT-4 call); no accuracy numbers are in the repo text (they are in the paper).
