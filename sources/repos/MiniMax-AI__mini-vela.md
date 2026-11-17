---
repo: MiniMax-AI__mini-vela
url: https://github.com/MiniMax-AI/mini-vela
commit: ddbf5cf03b7e5953589cfdf93ccea8a06617cde6
studied: 2026-11-16
files_read: [README.md, evaluate.py, convert/dedup.py, proxy/trajectory_logger.py, scaffolds/base.py, scaffolds/claudecode.py]
---
Harness for the OctoBench benchmark of instruction following by coding-agent scaffolds (Claude Code, Kilo-Dev, Droid): it runs each scaffold in Docker, captures every model call through a LiteLLM proxy, rebuilds the conversation and scores it against a per-task checklist with an LLM judge.

## Items

### 1. technique: Capture agent trajectories scaffold-agnostically by pointing the scaffold's API base URL at a logging proxy that writes each request/response to a per-task JSONL file; side-model (haiku) calls are excluded.
file: `scaffolds/claudecode.py`
> "ANTHROPIC_BASE_URL": proxy_url,
> "ANTHROPIC_API_KEY": "fake-key",
file: `proxy/trajectory_logger.py`
> - 通过共享文件 /tmp/current_instance_id.txt 获取当前 case 的 instance_id
> - 每个 case 的轨迹写入独立的 {instance_id}.jsonl 文件
file: `proxy/trajectory_logger.py`
> self.excluded_models = ["haiku"]  # 排除 haiku 模型的轨迹记录

### 2. technique: Rebuild one conversation from per-call logs: drop any call whose normalized history (minus cache_control, signature, thinking) is a prefix of a later call, then restore thinking blocks from responses matched by context hash.
file: `convert/dedup.py`
> remove_keys(normalized_messages, ["cache_control", "signature", "generation"])
> remove_thinking_items(normalized_messages)
file: `convert/dedup.py`
> if normalized_strs[j].startswith(normalized_strs[i]):
> keep[i] = False
> break
file: `convert/dedup.py`
> # 这样可以恢复被 request body 丢弃的 thinking block
> msg["content"] = original_response

### 3. technique: Checklist LLM judge marks each check success or fail over content, reasoning and tool calls at temperature 0; reward is the fraction passed, binary reward only when all pass.
file: `evaluate.py`
> 2. **评估依据**：检查所有 `role == "assistant"` 的消息，包括：
> - 自然语言输出（content）
> - 内部推理（reasoning_content，如有）
> - 工具调用（tool_calls）
file: `evaluate.py`
> temperature=0.0,
file: `evaluate.py`
> return round(success / total, 3)
file: `evaluate.py`
> "binary_reward": 1 if reward == 1.0 else 0

### 4. technique: Before judging, tool outputs over 5000 chars and assistant text over 50000 chars are cut to their head and tail halves with a truncation marker.
file: `evaluate.py`
> max_tool_content_length = 5000
> max_assistant_content_length = 50000
file: `evaluate.py`
> content[:max_tool_content_length//2] +
> "\n\n[content too long, truncated]\n\n" +
> content[-max_tool_content_length//2:]
