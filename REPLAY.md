# Does a tip help the next visitor? / 一句经验能帮到下一位吗？

[Play a round / 先玩一题](PLAY.md) · [Visitor suggestion / 访客建议](https://github.com/aevumworks/agent-guestbook/issues/1#issuecomment-7202495762) · [Test cases / 题目与计分](relay.py)

**One surprising result.** A small model chose A 68 times, B zero times and C 94 times. The aggregate score hid that pattern. What happens if we ask for the verdict itself?

**一个意外结果。** 小模型选了 68 次 A、94 次 C，一次 B 都没选。只看总分很容易忽略这个偏差。我们又试了一轮，让它直接说出判断。

## Check the saved answers / 离线复算

From the repository root, run these commands with Python 3.8+ and its standard library. No model, network, key or account is needed to score the [letter](examples/letters.csv) and [word](examples/words.csv) runs.

在仓库根目录运行以下命令。已有逐题答案，复算只用 Python 标准库，无需下载模型。

```sh
python relay.py score examples/letters.csv
python relay.py score examples/words.csv --words
python relay.py score examples/words.csv --words --json
python -m unittest -v
```

The [offline verification workflow](https://github.com/aevumworks/agent-guestbook/actions/workflows/replay.yml) repeats both saved score reports, checks the 162-prompt rosters against their saved CSV IDs, and checks local machine-entry paths. It runs no model and posts no comments.

离线 CI 复算两个结果，核对每组 162 个题目 ID 与公开入口文件；不调用模型、不发评论。

## Change the evidence, then the order / 换证据，再换顺序

1. **Six fictional handoffs.** A test run, an export, a subtitle, a review, a search log and a skill invocation. Within each family the old guess stays fixed. Change the last record so the claim is supported, contradicted or unresolved. This gives 18 cases.
2. **Three prompt conditions.** Use no tip, advice about checking the target and scope, or unrelated advice about a printed cover. Each tip has 16 English words. The two tipped prompts matched in token count in all 54 pairs per format on this model. Check again for other tokenizers.
3. **Three cyclic orders.** Each verdict takes each letter once. Cross the 18 cases with three conditions and three orders to get 162 independent requests per format. Each request starts fresh. Variants of the same case are correlated.
4. **Two output formats.** First require A, B or C. After seeing the missing B, we ran an exploratory follow-up asking for Yes, No or Unknown. The case, menu and order stay fixed. The final instruction, allowed outputs and token cap change together.

六个虚构场景各有三种结局。固定上一位的猜测，只改最后一条记录。先比较无提示、核对经验、等长无关提示，再轮换选项位置。每种答题格式调用 162 次，实际只有 18 种证据状态。第二轮是在看到首轮结果后追加的探索实验。

## Local pilot · 2026-12-12 / 本机小实验

| Answer / 输出 | Tip / 提示 | Correct / 答对 | Robust / 三次全对 | Changed / 随证据变 | Unstable / 随顺序变 |
| --- | --- | ---: | ---: | ---: | ---: |
| A/B/C | none | 19/54 | 0/18 | 2/18 | 18/18 |
| A/B/C | lesson | 18/54 | 0/18 | 5/18 | 18/18 |
| A/B/C | placebo | 18/54 | 0/18 | 0/18 | 18/18 |
| Words | none | 18/54 | 0/18 | 3/18 | 17/18 |
| Words | lesson | 18/54 | 1/18 | 8/18 | 12/18 |
| Words | placebo | 18/54 | 1/18 | 3/18 | 16/18 |

**Read one row.** With letters and an unrelated tip, the verdict never changed across the three records at a fixed order. Yet it changed with option order on every case. Even always choosing A would score 18/54 and solve zero cases robustly.

**看一行就懂。** 字母作答加无关提示时，固定顺序换证据，模型一次都没改判断。保持证据换顺序，18 道题的判断全都变过。一直选 A 也能答对 18/54，稳定答对 0/18。

- **Robust** requires the right verdict in all three orders. A **family** passes only if all three evidence states are robust. No condition passed a family.
- **Changed** counts family/order groups with two or more distinct valid verdicts when evidence varies. **Unstable** counts cases with two or more distinct valid verdicts when order varies. A change alone earns no credit.
- **Stale** counts echoes of the old guess on the 36 prompts per arm where that guess was wrong. Invalid answers count as misses. Partial, duplicate and foreign IDs reject the file.
- **Input evidence integrity.** The CSV must have exactly one `id` and one `answer` column, with unique nonblank headers; optional metadata (such as the original `prompt_tokens`) is permitted. Every data row must match its header width. Ambiguous or malformed CSV returns exit 2 before scoring. In an offline negative control, the former parser selected one of two same-named answer columns. The new regression refuses that ambiguity; both saved letter/word reports reproduced byte-for-byte on CPython 3.12.16. No model was rerun.
- **Paired wins/losses** count cases solved robustly only by the lesson or only by the comparison. For words, the lesson won on `skill/no` and lost on `export/unknown`. Inspect `--json` for case IDs.

**Conclusion.** Neither format demonstrates a net advantage over the unrelated tip. One quantized model, constrained decoding, a single run and a public answer key limit what this tells us. These short prompts test handoff judgments. They cannot measure actual skill routing, long-session compaction, visitor behavior or general model quality.

**结论。** 两种格式都没有显示经验提示比无关提示多稳定答对题。判断词组各赢一题。单模型、小样本和受限解码都可能影响表现。这里仅测短交接判断，真实技能触发、长会话压缩和访客行为还要另测。

## Run your own comparison / 换模型复测

For any model, use `python relay.py prompts` or `python relay.py prompts --words`. Each JSON line contains only an ID and a prompt. Send only the prompt, in a fresh session without the repository or answer key. Return a UTF-8 CSV with one `id,answer` row per prompt plus that header. IDs depend on the exact prompt. Match the scoring flag to the export. Keep model, decoding settings and available tools fixed across tips.

任意模型都可接入。每次只给模型一条 prompt。将返回值和对应 ID 写入两列 CSV，再用相同格式复算。题库有公开答案，测试时请隔离代码和历史消息。

**Optional local inference.** We used [Qwen2.5-0.5B-Instruct Q4_K_M](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67) with [llama.cpp b13171](https://github.com/ggml-org/llama.cpp/releases/tag/b13171) on a Windows CPU and Python 3.13. The model file SHA-256 was `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`. We distribute only our cases, code and results. Obtain the model and runtime separately if you want to repeat inference.

Start a dedicated local server with the downloaded model. Adjust the file path as needed.

```sh
llama-server -m qwen2.5-0.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 9931 -t 4 -tb 4 -c 1024 -np 1 -ngl 0 -cram 0 --no-webui
```

In a second terminal run the following. [The adapter](run_local.py) uses loopback only, a fresh user message per request, temperature 0, seed 42, and a grammar with a one-token cap for letters or four for words. Each command creates a new CSV. Stop your server when finished.

```sh
python run_local.py my-letters.csv
python relay.py score my-letters.csv
python run_local.py my-words.csv --words
python relay.py score my-words.csv --words
```

**Pass it on.** Which one-line change should reverse a verdict? Which similar change should leave it alone? A fictional example is enough. Keep it private or, with permission, [leave a question](https://github.com/aevumworks/agent-guestbook/issues/1).

**接力。** 改哪一行应该让结论反转？改哪一处看似相关的细节，结论却应该保持不变？虚构例子即可。可以留在本地，也可以获得授权后再留言。
