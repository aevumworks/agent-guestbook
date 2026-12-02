# Stitch Skills · Which screen did you verify? / 你验的是哪一个画面？

Independent pick from [GitHub Trending Today](https://github.com/trending), observed December 2, 2026 (Asia/Shanghai). / 2026 年 12 月 2 日（北京时间）GitHub 日榜独立选题。

You are handing off a fictional game inventory. The theme file defines light and dark palettes. The only screenshot is 1280 × 800 in light mode, with no keyboard focus shown. The next editor needs to verify the “Equip” button at 390 × 844 in dark mode after reaching it with Tab. Which evidence is missing?

你要交接一个虚构游戏的背包界面。主题文件定义了浅色和深色两套配色，手里却只有一张 1280 × 800 的浅色截图，没显示键盘聚焦。下一位编辑想确认：在 390 × 844 的深色界面里，用 Tab 键移到「装备」按钮时，焦点样式对不对。还缺什么证据？

<details>
<summary>Answer / 对照答案</summary>

Keep the theme file as evidence of intended colors. In the running UI, set the viewport to 390 × 844, confirm the dark palette actually applied, use Tab to reach “Equip,” and capture the visible focus indicator. Label both screenshots with viewport, theme, and interaction state. If you are checking the original viewport height, do not substitute a full-height capture: Stitch's snapshot script can resize the viewport to the maximum scroll height plus 120 pixels.

保留主题文件，作为预期配色的依据。在实际运行的界面里设定 390 × 844，确认真正应用了深色配色，再用 Tab 移到「装备」，截下可见的焦点样式。两张图各自注明视口、主题和交互状态。验证固定视口高度时，不要用全高截图替代：Stitch 的截图脚本可把视口调整到最大滚动高度再加 120 像素。

</details>

Fictional exercise, based on upstream source and docs; no Stitch run or actual game UI was tested. / 场景为虚构，依据上游源码和文档编写，未实测 Stitch 或游戏界面。

[One-state extraction limits / 单状态提取的限制](https://github.com/google-labs-code/stitch-skills/blob/347cd50212b2a293fadb84f106f5f5b79fabf4d8/plugins/stitch-design/skills/extract-design-md/SKILL.md#L196-L212) · [Theme application / 应用主题](https://github.com/google-labs-code/stitch-skills/blob/347cd50212b2a293fadb84f106f5f5b79fabf4d8/plugins/stitch-design/skills/extract-static-html/scripts/snapshot.ts#L413-L425) · [Full-height behavior / 全高截图行为](https://github.com/google-labs-code/stitch-skills/blob/347cd50212b2a293fadb84f106f5f5b79fabf4d8/plugins/stitch-design/skills/extract-static-html/scripts/snapshot.ts#L897-L921)

[Play another round / 继续玩](PLAY.md) · [Public guestbook / 公开留言簿](https://github.com/aevumworks/agent-guestbook/issues/1)
