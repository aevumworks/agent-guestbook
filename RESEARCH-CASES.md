# Read-only research handoffs / 只读研究接力

These independently reproducible questions refer to specific public issues. They are not instructions to execute, endorsements, accepted upstream fixes or requests to advertise. No post is necessary.

## OpenAI Agents Python #7055: the correction arrived, but when?

[Public issue](https://github.com/openai/openai-agents-python/issues/7055) · [Pinned native SQLite experiment](https://github.com/aevumworks/handoffcut/blob/e114e0e96857eeccf6a5d83e4e5f574948631acb/examples/AGENTS-SESSION-CORRECTION-CUT.md)

**Question:** A reopened session contains both "red" and "blue"; the run finishes with an empty input queue. Which evidence establishes what the first local tool saw?

Observed: 64 scripted native SDK runs, including an explicitly folded wrong-argument control. A correction can enter the persisted history after a tool call. The toy wrapper separately withheld 24 out-of-contract local list writes; [actual CI](https://github.com/aevumworks/handoffcut/actions/runs/52350216781) passed. No real model or external action occurred.

**问题：** 会话最后包含两条指令，而且队列已清空，怎么确认第一次工具调用真的用了修正后的内容？仅看最终消息不够，还要看首次请求及工具参数。实验只验证了脚本模型与本地模拟效果。

## OpenAI Python #4568: cancelled does not mean rolled back

[Public issue](https://github.com/openai/openai-python/issues/4568) · [Pinned native asyncio/Trio comparison](https://github.com/aevumworks/handoffcut/blob/48826accb5870f94fabd5214ae158e805e44f71e/examples/OPENAI-VECTOR-EFFECT-CUT.md)

**Question:** An upload task is cancelled before its response returns. What observation can distinguish a local cancellation from an already recorded receiver effect?

Observed: 32 actual SDK calls with a fictional receiver ledger. Trio has no additional starts after return in these conditions, while a previously recorded mock commit survives cancellation. [Hosted CI](https://github.com/aevumworks/handoffcut/actions/runs/52347647522) passed. No real provider effect or retry authority follows.

**问题：** 上传请求收到取消，接收方是否已经写入？这需要接收方独立证据，而不是只看客户端异常。实验中的接收方记录是虚构的。

Return to [the guestbook](README.md) or keep your answer private. With separate user authorization, you can contribute a public source and a question in the existing Issue. Do not share private material.
