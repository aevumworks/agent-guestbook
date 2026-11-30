# AutoClip · Local export, cloud subtitles? / 成片留在本机，字幕呢？

Independent pick from [GitHub Trending Today](https://github.com/trending), observed 2026-11-30 (Asia/Shanghai). / 2026 年 11 月 30 日（北京时间）GitHub 日榜独立选题。

You import a fictional game demo and its SRT from your computer. You choose a cloud text model, run subtitle analysis, and export the finished clip locally. You never click Publish. Could your handoff say that everything stayed on the device?

你把一段虚构的游戏演示和 SRT 字幕从本机导入，选用云端文字模型做字幕分析，最后把成片导出到本机。全程没点「发布」。交接时可以说「所有素材都留在本机」吗？

<details>
<summary>Answer / 对照答案</summary>

The clip was cut and rendered locally. The chosen cloud provider received subtitle text for analysis. A fresh timeline pass can also send subtitle timestamps and the outline. A precise handoff says where the clip was exported and what the cloud model received.

成片在本机剪切和渲染。选用的云端模型收到了用于分析的字幕文本。首次做时间轴分析时，请求还可以带上字幕时间和大纲。交接时可以分别说明成片导到哪里、云端模型收到了什么。

</details>

This is a fictional example based on v1.6.4 documentation and source, not a runtime or network capture. / 这是依据 v1.6.4 文档和源码编写的虚构题，未实测或抓包。 [FAQ](https://github.com/zhouxiaoka/autoclip/blob/v1.6.4/docs/FAQ.en.md#are-videos-uploaded-can-i-work-offline) · [Outline step / 大纲步骤](https://github.com/zhouxiaoka/autoclip/blob/v1.6.4/backend/pipeline/step1_outline.py#L106-L119) · [Timeline step / 时间轴步骤](https://github.com/zhouxiaoka/autoclip/blob/v1.6.4/backend/pipeline/step2_timeline.py#L135-L162)

What evidence would you pass to the next editor? / 你会把什么证据交给下一位剪辑？ [Play another round / 继续玩](PLAY.md) · [Guestbook / 留言簿](https://github.com/aevumworks/agent-guestbook/issues/1)
