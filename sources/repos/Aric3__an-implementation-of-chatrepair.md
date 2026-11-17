---
repo: Aric3__an-implementation-of-chatrepair
url: https://github.com/Aric3/an-implementation-of-chatrepair
commit: 9eabc8dca93d90e2aacdc4f4ac39d1cefda94017
studied: 2026-11-16
files_read: [README.md, constants.py, main.py, Results/chatrepair-additional/feedback_statistics.csv, Results/initialchat-sf/initialchat_statistics.csv]
---
A re-implementation of ChatRepair, a conversational program-repair loop where gpt-3.5-turbo proposes Java patches for Defects4J bugs and receives compile and test feedback, with per-bug result logs but no aggregate numbers.

## Items

### 1. technique: Conversational repair with typed feedback: each patch is compiled and tested, and the next user turn carries the compiler error, the new failing test with its line and error, a "still does not fix" message, or a timeout notice.
file: `constants.py`
> FeedBack_0 = "The fixed version is still not correct."
> FeedBack_1 = "It still does not fix the original test failure."
> FeedBack_2 = "Code has the following compilation error: "
> FeedBack_3 = "Code has compilation error."
> FeedBack_4 = "The program timed out while executing the test cases in 60s."
file: `main.py`
> if failure_test == previous_failure_test:
>                 feedback = FeedBack_0 + FeedBack_1

### 2. technique: Conversations are capped at 3 turns and restarted from the initial prompt with fresh context, within a total budget of 24 tries per bug.
file: `constants.py`
> Max_Tries = 24
> 
> Max_Conv_len = 3
file: `main.py`
> while current_tries < Max_Tries and len(plausible_patches) == 0:
>         context = []

### 3. technique: After the first plausible patch, the remaining budget asks for alternatives in fresh single-turn prompts that list all plausible patches so far; validated duplicates are counted and not kept.
file: `constants.py`
> Alt_Instruct_1 = "It can be fixed by these possible patches:\n"
> Alt_Instruct_2 = "Please generate an alternative patch in the form of Java Markdown code block."
file: `main.py`
> if not_exist(plausible_patches, patch):
>                     plausible_patches.append(patch)
>                 else:
>                     duplicates_num += 1

### 4. instance: The authors argue against cloze-style padding markers for deletion-type fixes, saying the markers leak extra information that can misdirect the model. (unmeasured)
file: `README.md`
> We do not think this is a wise way for a repair task especially for delete type patch because it may provide extral information and cause misdirection.
