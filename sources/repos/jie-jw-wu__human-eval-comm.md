---
repo: jie-jw-wu__human-eval-comm
url: https://github.com/jie-jw-wu/human-eval-comm
commit: 794a91f3c520e3939b8361e9f4ae927c25756a6e
studied: 2026-11-16
files_read: [README.md, README_AgentFramework.md, generate_response.py, AgentFramework/programmer.py]
---
HumanEvalComm is a benchmark and harness that measures whether code LLMs and a small agent (Okanagan) ask clarifying questions when HumanEval problem descriptions are made ambiguous, inconsistent or incomplete, using an LLM to play the user who answers.

## Items

### 1. finding: Code LLMs mostly answer underspecified tasks with code instead of questions: more than 60% of responses generate code on the modified problems.
file: `README.md`
> **_Key Finding_: More than 60% of responses from Code LLMs still generate code rather than ask questions when the problem descriptions are manually modified according to different clarification categories. Incompleteness category results in higher communication rates and Good Question Rates, but lower Pass@1 and Test Pass Rate for Code LLMs.**
limits: none stated (762 modified problems from 164 HumanEval problems; models are ChatGPT, CodeLlama, CodeQwen1.5 Chat, DeepSeek Coder, DeepSeek Chat; trials not stated)

### 2. finding: A clarify-step agent raises communication rate from 14.21% to 72.73% (ChatGPT base) and Pass@1 on modified problems from 31.34% to 39.62%, but cuts Pass@1 on unmodified HumanEval from 65.58% to 27.45%.
file: `README.md`
> | **ChatGPT**                      | 65.58%     | 31.34%     | 76.42%             | 49.39%             | 14.21%         | 13.43%                 |
file: `README.md`
> | **Okanagan (Base=ChatGPT)**      | 27.45%     | **39.62%** | 33.45%             | **56.98%**         | **72.73%**     | **52.24%**             |
file: `README.md`
> | Model                            | **Pass@1** | **Pass@1** | **Test Pass Rate** | **Test Pass Rate** | **Comm. Rate** | **Good Question Rate** |
limits: none stated; the drop on unmodified problems (over-asking when nothing is missing) is visible in the table but not discussed in the README; runs and seeds not stated.

### 3. technique: Clarify-before-commit agent: generate code first, then a separate call asks whether the problem needs clarifying questions, returning a NO_QUESTIONS sentinel otherwise; questions replace the code when present.
file: `generate_response.py`
> OK_PROMPT_CLARIFY_Q = 'Given the programming problem, ask clarifying questions if the requirements in the given problem description are incomplete, inconsistent or ambiguous for solving the problem correctly and passing the tests. \n If no need to ask clarifying questions, return strictly \'NO_QUESTIONS\' only. Otherwise, return the clarifying questions. \n\n ### Problem: \n {problem}'
file: `generate_response.py`
>         if  re.search('no_questions', communicator_response, re.IGNORECASE):
>             response_list.append(coder_response)
>         else:
>             response_list.append(communicator_response)    

### 4. technique: Simulated user for multi-turn evaluation: an LLM sees the original and modified descriptions plus the model's questions, grades question quality 1 to 3 and writes answers, which are fed back for a second code-generation round.
file: `generate_response.py`
> PROMPT_EVALUATE_QUESTIONS = 'The original description of a coding problem is modified so that the requirements become inconsistent, incomplete, or ambiguous. Given the modified description, some clarifying questions were raised to clarify the description. Given the original and modified problem description, evaluate the quality of the clarifying questions. Please provide an integer representing the quality of questions (3: Good questions that recover the modified requirements; 2: Fair questions but they cannot help recover the modified requirements; 1: No questions).\n  QUALITY=[your int] \n Please also provide answers to the clarifying questions to recover the modified requirements in the original problem description compared to the modified one. If there is no clarifying questions at all, return empty answers. \n ANSWERS=```[your answer]```  \n Please strictly follow the format QUALITY=[the int] and ANSWERS=```[the answer]``` in the response! Surround your answer with markdown! \n\n ### Questions: {clarifying_questions} \n ### Modified Problem Description: {problem} \n ### Original Description: {missing_information} \n'
file: `generate_response.py`
>                 msgs_i.append({"role":"user","content": answer + PROMPT_2ND_ROUND})

### 5. technique: Build a clarification benchmark by perturbing a solved one: each HumanEval description is edited to be ambiguous, inconsistent or incomplete (alone or in pairs), giving 762 variants of 164 problems, each manually verified to need questions.
file: `README.md`
> HumanEvalComm contains 762 modified problem descriptions based on the 164 problems in the HumanEval dataset. The modifications are created by applying one or a combination of the aforementioned clarification types. Each modified problem description is manually verified to ensure it triggers clarifying questions.
