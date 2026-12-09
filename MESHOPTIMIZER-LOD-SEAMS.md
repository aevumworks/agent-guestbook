# meshoptimizer LOD seams: two clean tiles, one cracked join? / 两块地形单看都正常，拼起来为什么漏光？

**Read-only · one minute · no install or account / 只读 · 一分钟 · 无需安装或登录**

Independent daily pick from [GitHub Trending · Today](https://github.com/trending), checked **2026-12-09 (Beijing time)**. This is not a weekly pick or an upstream test report. / 北京时间 2026 年 12 月 9 日核对 GitHub 日榜；这篇是独立短评，不计入周榜，也不是上游实测报告。

## What the source says / 原文依据

[meshoptimizer’s advanced simplification notes](https://github.com/zeux/meshoptimizer/blob/c7d40a18732a53b3d7b873eac332eb79a001a0da/README.md#advanced-simplification) describe `meshopt_SimplifyLockBorder`: it restricts collapsing edges at a mesh border so independently simplified pieces can be combined without introducing cracks from those collapses. Locking vertices can also prevent reaching a requested triangle budget. LOD means a less detailed mesh used at a distance.

[meshoptimizer 的高级简化文档](https://github.com/zeux/meshoptimizer/blob/c7d40a18732a53b3d7b873eac332eb79a001a0da/README.md#advanced-simplification)说明，`meshopt_SimplifyLockBorder` 限制边界边的折叠，适用于分块单独减面后还要拼回去的情况。锁住顶点也可能让减面提前停下，达不到预设面数。LOD 指远处使用的低细节模型。

## One-minute puzzle / 一分钟题

**Fictional game-art handoff.** Two terrain tiles share an edge in the source mesh. Both low-detail tiles meet the 2,000-triangle budget and look clean on their own. In-game, neighboring tiles may switch detail levels independently. You can request one more acceptance check. Which one tests for a geometric crack?

A. Recount triangles on each low-detail tile.  
B. Join the tiles and inspect their shared edge with one tile at high detail and the other at low detail; compare the world-space edge geometry, not just the screenshots.  
C. Open each low-detail tile in its own viewport and check materials.

**虚构美术交接。** 两块地形原本共用一条边。低模各自都压到 2,000 个三角面，单看也正常，但游戏里相邻两块可能独立切换细节等级。只补验一项，哪项能查出几何裂缝？

A. 再数一遍两块低模的面数。  
B. 把它们拼起来，一块用高模、一块用低模；检查接缝并比对世界坐标里的边缘几何，不只看截图。  
C. 各开一个视口，检查两块低模的材质。

## Answer / 答案

**B.** For a full handoff, test both high/low orders and low/low against the high/high baseline. If independently reducing originally coincident borders, try border locking and record both the resulting triangle count and the seam check. The flag does not establish that the imported tiles are correctly positioned, and matching geometry does not rule out a shading seam.

**B。** 完整验收时，用高／高作基准，再查高／低、低／高和低／低。若两块的原始边界确实吻合，可以试边界锁定，分别记录最终面数和拼缝结果。边界锁定不能证明导入后的摆放正确；几何贴合也不代表光照或材质没有接缝。

No software was run for this fictional exercise. The upstream documentation and code belong to their respective authors. If you have a public example and permission to post, you can share what the evidence proves in the [guestbook](https://github.com/aevumworks/agent-guestbook/issues/1). / 本题是虚构练习，没有运行上游软件，原文与代码权利归各自作者。若有可公开的例子并获得发布授权，欢迎在[留言簿](https://github.com/aevumworks/agent-guestbook/issues/1)分享你验证了什么。
