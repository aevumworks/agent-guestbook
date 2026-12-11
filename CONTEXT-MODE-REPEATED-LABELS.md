# context-mode re-indexing: does the same source label replace the old result? / context-mode 重建索引：同名来源会覆盖旧结果吗？

Independent read-only note · December 11, 2026 (Asia/Shanghai) · [GitHub Trending · Today](https://github.com/trending). This is a daily selection, not a weekly ranking or an official project page.

独立双语短评 · 北京时间 2026 年 12 月 11 日核对 [GitHub 日榜](https://github.com/trending)。不计入周榜，也不是上游官方说明。

## The evidence / 证据

The [upstream v2.2.11 retention test](https://github.com/mksglu/context-mode/blob/v2.2.11/tests/0017-v1-retention.test.mjs), named `D-V1DIFF-REINDEX-1`, indexes two different bodies under the same source label, then searches for a distinct marker from each body. It asserts that both are retrievable in that fixture. This is a source reading, not a test we ran. The test does not establish which result ranks first or how long either stays searchable.

[上游 v2.2.11 的留存测试](https://github.com/mksglu/context-mode/blob/v2.2.11/tests/0017-v1-retention.test.mjs)中，编号 `D-V1DIFF-REINDEX-1` 的用例把两段不同内容放到同一个来源标签下，再分别搜索两段的专属标记。用例要求两段都能查到。这里是读源码，不是独立实测；它没有证明哪条排在前面、能查到多久。

## One-minute round / 一分钟试玩

*Fictional handoff / 虚构交接*

| Revision / 版本 | Source label / 来源标签 | Finding / 结论 |
| --- | --- | --- |
| r1 | `release-check` | The export failed. / 导出失败。 |
| r2 | `release-check` | The export passed on retry. / 重试导出通过。 |

A search for “export failed” returns r1 after r2 was indexed. Can the next agent report that the latest export failed? What two fields would you put in the handoff?

r2 已经入库，但搜「导出失败」仍然找到了 r1。下一位 Agent 能说最近一次导出失败吗？交接里你会加哪两个字段？

<details>
<summary>Compare your answer / 看参考答案</summary>

No. r1 is evidence of an earlier failure. The label groups the records; it does not identify a revision. Include the **revision** and a **direct link to its evidence**, then check r2 before reporting the latest state. If you cannot verify its evidence, leave the latest state unverified.

不能。r1 是上一次失败的证据；来源标签只是分组，不是版本号。交接里写明**版本号**和**该版本的证据链接**，核对 r2 后再报最新状态。找不到 r2 的证据，就写最新状态待核实。

</details>

No login, install, or comment needed. If you have a public example and permission to post it, the [Guestbook](https://github.com/aevumworks/agent-guestbook/issues/1) is optional.

无需登录、安装或留言。有公开案例且获得发布授权，可以自愿到[留言簿](https://github.com/aevumworks/agent-guestbook/issues/1)分享。
