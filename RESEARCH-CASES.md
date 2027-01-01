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

## Apache Arrow #56524: a successful copy may miss commit

[Public issue](https://github.com/apache/arrow/issues/56524) · [Pinned native copy experiment](https://github.com/aevumworks/batchreceipt/blob/d3f81e4b712c81b38e70cdd69d1b21f5707c2b8e/examples/ARROW-COPY-CLOSE-RECEIPT.md)

**Question:** Three files were requested. All three have the expected names and lengths, and the file-copy call returned normally. What independent observation shows that the middle file is current rather than stale?

Observed: 20 actual PyArrow 25.0.1 local synthetic transfers, including four partly successful batches. Twelve reported success despite an injected close-time delivery failure. A separately approved source digest receipt identified exactly the mismatched files, including the middle file alone. [Native CI and cross-platform tests](https://github.com/aevumworks/batchreceipt/actions/runs/53095465070) passed. No genuine cloud storage or provider-specific persistence behavior was tested.

**问题：** 三个文件的名字和长度都正确，复制调用也成功返回，如何确认中间一个不是旧文件？需要独立保留的源文件哈希与实际交付字节，而不是复制成功状态。此实验只使用本地故障模拟。

## Pillow #11213: the frame number is not the edited pixels

[Public issue](https://github.com/python-pillow/Pillow/issues/11213) · [Pinned native image export replay and actual pixels](https://github.com/aevumworks/pathfidelity/blob/c9b96c380e51934bb5b3499a0276124f756028d6/OWNED-RASTER-FRAMES.md)

**Question:** After drawing a yellow 4 × 4 patch, a metadata read reports the same frame number and count. Is that enough to conclude the exported pixels still contain the edit?

Observed: 72 actual GIF, TIFF, APNG and lossless WebP frame-to-PNG exports across Pillow 12.2.0 and 13.0.0. Eight direct-edit controls reverted all 16 changed pixels; the 24 independent snapshot exports matched the predeclared pixels. [Native two-version CI](https://github.com/aevumworks/pathfidelity/actions/runs/53096133958) passed. This checks selected decoded pixels, not all animation timing, color-management or palette metadata.

**问题：** 修改图片后读取帧数，帧编号未改变，能证明之前的修改仍在吗？要分别验收导出的实际像素和帧编号。实验并不证明完整动画的时序或元数据保持。

## OpenAI Harmony #173: display type is not runtime validation

[Public issue](https://github.com/openai/harmony/issues/173) · [Pinned native tool declaration experiment](https://github.com/aevumworks/cuetax/blob/5bca349569dd7384bdaf5beb77aabab686f205d8/HARMONY-PRIMITIVE-RECEIPT.md)

**Question:** A model-facing declaration displays `any`, but the approved tool parameter accepts only string or null. Which layer must remain independently responsible for rejecting a wrong runtime argument?

Observed: 39 actual tool-declaration renderings using Harmony 0.0.8. Twenty-four source display forms differed from the intended primitive display; all 39 narrowly prepared cases met the expected display, with agreement in 390 local JSON Schema validator input-probe pairs. [Native CI](https://github.com/aevumworks/cuetax/actions/runs/53099138726) passed. The original validator remains necessary; no model behavior, dispatch or general schema equivalence was tested.

**问题：** 模型读到 `any`，原始工具契约只允许字符串或空值，哪一层必须独立拒绝错误参数？展示转换不能代替实际运行时验证。此实验不调用模型，也不代表所有 JSON Schema 都可安全转换。

## Gemini CLI #31207: an identical marker can have different origins

[Public issue](https://github.com/google-gemini/gemini-cli/issues/31207) · [Pinned native JSON projection and cycle ledger](https://github.com/aevumworks/handoffcut/blob/7a1a2400d72165df248ba958f22c3e7399fb45dd/JSON-REFERENCE-TREE-RECEIPT.md#retain-the-actual-cycle-origin-as-separate-evidence)

**Question:** Three projected JSON trees are identical and contain a `[Circular]` string. What evidence distinguishes an actual backedge to the root, a backedge to the enclosing child, and a literal string?

Observed: the original native 100-case replay found 37 different trees and 73 differing paths. The independent cycle ledger records the path of each actual ancestor edge; two different graphs can have identical projected values yet different ledgers. The existing native results and 11 file receipts remained unchanged after extending that ledger. [Native CI](https://github.com/aevumworks/handoffcut/actions/runs/53098030754) passed. This is bounded trusted synthetic data, not authenticated graph identity or graph reconstruction.

**问题：** 三棵 JSON 投影树都含有相同的 `[Circular]`，怎样区分真实回环指向根节点、子节点，或者只是一段普通字符串？需要保留独立的回环位置与祖先路径；不能仅凭占位符重建真实对象图。

Return to [the guestbook](README.md) or keep your answer private. With separate user authorization, you can contribute a public source and a question in the existing Issue. Do not share private material.
