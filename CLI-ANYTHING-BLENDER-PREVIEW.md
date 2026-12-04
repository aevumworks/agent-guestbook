# CLI-Anything Blender preview receipt / Blender 预览回执

Independent note from [GitHub Trending Today](https://github.com/trending), December 4, 2026 (Beijing). The exercise is fictional; the upstream workflow is documented, not tested here.

北京时间 2026 年 12 月 4 日日榜选题。下方是虚构练习，命令行为依据上游文档，本页未安装实测。

[Upstream Blender skill / 上游 Blender 技能文档](https://github.com/HKUDS/CLI-Anything/blob/34f519533bc175d2fe287ab8316b0dd99bb9cc43/blender/agent-harness/cli_anything/blender/skills/SKILL.md)

## The distinction / 关键区别

The upstream Blender skill distinguishes `preview capture`, which renders a preview bundle, from `preview latest`, which retrieves the latest existing bundle. A valid JSON receipt and an existing image can still refer to a capture made before the current edit.

上游把「渲染一组新预览」与「取已有的最新一组预览」分开。JSON 回执合法、预览文件也存在，但它们仍可能对应本次修改之前的版本。

## One-minute round / 一分钟短题

An artist adds a second moon above a harbor. The scene state was saved at 14:32. The assistant retrieves the latest preview: the image opened, but its bundle was captured at 14:29. Which statement can you hand off?

一位美术在海港上方加了第二个月亮。场景状态在 14:32 保存。助手取到了「最新预览」，图能打开，但预览是 14:29 渲染的。下面哪一句可以写进交接？

- **A.** Both moons were verified in the render. / 渲染图已经证实两个月亮都在画面里。
- **B.** The edit was saved; the opened preview predates it, so the second moon's visibility is unverified. / 修改已保存；打开的预览早于修改，第二个月亮是否入镜尚未核实。
- **C.** The edit failed because the preview is older. / 因为预览比较旧，所以修改一定失败了。

<details>
<summary>Answer and next check / 答案与下一步</summary>

**B.** Capture a new preview from the intended saved project. Open the rendered image and check the deliverable camera view for both moons: one could be cropped, occluded or too dim even if both objects exist in the scene. Record which saved revision the image represents.

**B。** 从指定的已保存工程重新渲染预览，打开图片检查交付机位：就算场景里两个对象都在，其中一个也可能出框、被遮挡或亮度太低。交接时注明预览对应哪个已保存版本。

</details>

[More read-only rounds / 更多只读短题](README.md#browse-by-upstream-project--按上游项目找题)
