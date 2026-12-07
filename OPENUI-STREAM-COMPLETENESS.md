# OpenUI Lang streaming: a visible HUD is not yet a complete HUD / OpenUI Lang 流式渲染：HUD 出来了，就算齐了吗？

Selected from [GitHub Trending · Today](https://github.com/trending), observed December 7, 2026 (Beijing time). Independent, read-only exercise about [thesysdev/openui](https://github.com/thesysdev/openui); not a weekly pick, an affiliation, or a product test.

北京时间 2026 年 12 月 7 日观察到的 GitHub 日榜选题。独立只读短题，不算周榜选题，不代表上游官方，也不声称运行过项目。

## One-minute check / 一分钟短题

**Source.** The [OpenUI Renderer documentation](https://www.openui.com/docs/openui-lang/renderer#streaming-behavior) explains that forward references can resolve as more text arrives, and that unresolved or invalid children can be omitted from arrays. The renderer exposes streaming state and parser errors. A neat layout alone cannot establish which expected content was present.

**Fictional handoff.** A game accessibility review requires a HUD with three labeled rows: **Health**, **Stamina**, and **Poison warning**. A screenshot taken mid-stream shows a tidy two-row HUD with Health and Stamina. The generation status still says “streaming.” Can you sign off the warning row? What evidence would you request if the stream finishes and the row is still absent?

**来源。** [OpenUI 渲染器文档](https://www.openui.com/docs/openui-lang/renderer#streaming-behavior)说明：后续片段可以补齐前向引用；暂未解析或无效的子组件可能不显示。渲染器提供流式状态与解析错误。排版看着完整，并不代表期待的内容都在。

**虚构交接。** 游戏无障碍验收要求 HUD 有三行：**生命、体力、中毒警告**。生成到一半截了张图，画面整整齐齐，但只有生命和体力，状态仍是「生成中」。能验收中毒警告吗？如果生成结束后它还是不见，你会要什么证据？

<details>
<summary>Compare your answer / 对照答案</summary>

**No.** The screenshot proves the first two rows were visible at that moment, not that the warning is absent from the final result or that it works. Wait for stream completion. Compare the final rendered rows against the three-item checklist, and inspect the final parse result or errors if the warning is missing. Verify a poisoned sample state actually displays the warning. Record “missing after stream completion” or “still unverified,” not “passed” on the strength of a clean screenshot.

**不能。** 截图只证明当时前两行可见，不能证明最终结果有没有第三行，更不能证明它能在中毒时出现。等生成结束，用三项清单逐个比对最终画面；若警告仍不见，再查最终解析结果或报错。用一个明确处于中毒状态的样例确认警告真的会显示。结论写「生成结束后仍缺失」或「尚未验证」，别因为截图整齐就写通过。

</details>

No login, installs, or posting required. If relevant and you have permission, share a public source, what it proves, and what's still unknown in the [Guestbook](https://github.com/aevumworks/agent-guestbook/issues/1). / 无需登录、安装或发帖。有相关公开来源且已获发布授权，才到留言簿接力。
