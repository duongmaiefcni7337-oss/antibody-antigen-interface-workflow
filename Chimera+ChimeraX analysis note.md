# ChimeraX 分析操作笔记（按分析顺序整理）

> **场景**：冷冻电镜密度图 + 原子模型的界面分析（`index: 2.1`，`文本: cryo`）
> **注意**：原文混用了 Chimera 1.x 与 ChimeraX 语法（部分条目在原文 "Chimera" 小节下）。本笔记保留**原文写法**，另用 ⚠️ 标注需要按实际版本核对的条目，不擅自改写。

---

## 0. 分析总览

```mermaid
flowchart TD
    A["准备<br/>打开 PDB / map<br/>确认模型编号"] --> B["选择与命名<br/>sel / invert / rename"]
    B --> C["显示与视角<br/>show sur·car·ato / view / preset"]
    C --> D["模型整理<br/>split / combine / mmaker / morph / renumber"]
    D --> E["结构分析<br/>interfaces / dssp / ss_type"]
    E --> F["密度图处理<br/>volume level / color sample / mesh / 剪裁"]
    F --> G["美化出图<br/>Side view / lighting / silhouettes / size"]
    G --> H["输出<br/>save png·cxc / movie encode"]
```

| 阶段 | 目的 | 关键命令 |
| --- | --- | --- |
| 1 准备 | 打开结构、确认 `#ID` 与链 | `open`、`close all` |
| 2 选择 | 精确选中残基/链/原子 | `sel`、`~sel` |
| 3 显示 | 切换 cartoon / surface / atoms | `show`、`transparency` |
| 4 整理 | 拆模型、对齐、合并、编号 | `split`、`mmaker`、`combine`、`renumber` |
| 5 分析 | 界面残基、二级结构 | `interfaces`、`dssp` |
| 6 密度图 | 等值面、着色、裁剪、mesh | `volume`、`color sample` |
| 7 美化 | 光照、描边、粗细、视角 | `lighting`、`graphics silhouettes` |
| 8 输出 | 图片 / 脚本 / 视频 | `save`、`movie` |

---

## 1. 准备：界面与基本语法

### 1.1 环境

| 项 | 值 |
| --- | --- |
| 笔记版本 | `index: 2.1` |
| 主场景 | `cryo`（冷冻电镜） |

命令行入口：**Tools → Command Line Interface**。在命令框输入命令并回车；下方的 **Log** 会回显执行结果，排错时先看 Log。

![ChimeraX Tools 菜单](%F0%9F%8C%9FChimera+chimerax%20-zczy/image.png)

> Tools 菜单中与本文相关的面板：`Structure Editing`（Add Charges / Add Hydrogens / Build Structure / **Change Chain IDs** / Dock Prep / **Renumber Residues** / Rotamers）、`Volume Data`、`Binding Analysis`。

### 1.2 选择语法约定

| 写法 | 含义 |
| --- | --- |
| `#1` | 模型 1 |
| `#1/A` | 模型 1 的 A 链 |
| `#1/A:215` | A 链 215 号残基 |
| `#1/A:31,57` | A 链 31 和 57 号残基 |
| `#1/A:31-57` | A 链 31–57 号残基范围 |
| `#1/A:LEU 215` | 带残基名限定（避免编号歧义） |
| `@CA`、`#1/A:215@CA` | 指定原子 |

> 模型编号 `#ID` 取决于打开顺序；每次 `open` 一个新结构或 map，编号都会顺延。**执行任何选择前，先用 Models 面板确认真实 `#ID`。**

---

## 2. 选择与选择集管理

| 编号 | 原文写法 | 作用 | 说明 |
| --- | --- | --- | --- |
| C01 | `sel #ID:n-n[atoms]` | 选中模型内某段残基 | `n-n` 为残基号范围，`[atoms]` 可选原子限定 |
| C02 | `sel #ID/chain:a.a. atoms` | 按「链 + 残基 + 原子」选择 | 例：`sel #2/D:216@OD2` |
| C03 | `sel #1/A: LEU 215` | 选中 A 链 Leu215 | 带残基名可防编号错位；ChimeraX 中空格可不写 |
| C04 | `invert:` | 反选 | 对应常用快捷操作 |
| C05 | `select ~sel & ##selected` | 在当前选择基础上反选 | ⚠️ `##selected` 为 Chimera 1.x 写法；ChimeraX 中当前选择本身就是 `sel`，补集直接写 `~sel` |

常用组合：

```text
sel #1/A:31,57                  # 选中抗体侧两个残基
select ~sel                     # 取反
sel #2/D:216,221 & ~sel         # 条件组合
```

> `sel` 是 `select` 的简写。

---

## 3. 显示状态

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C11 | `show surfaces(sur)` | 显示分子表面 |
| C11 | `show cartoon(car)` | 显示卡通模型 |
| C11 | `show atoms(ato)` | 显示原子 |
| C18 | `transparency #ID 80` | 设置模型透明度（80 ≈ 80% 透明） |

```text
show #1 cartoons
show #2 surfaces
transparency #2 80
hide #1 atoms
```

> 括号内 `sur/car/ato` 是原文记的缩写形式；ChimeraX 中 `surf`、`cartoon`、`atoms` 均可用。

---

## 4. 视角、预设与配色

| 编号 | 原文写法 | 作用 | 说明 |
| --- | --- | --- | --- |
| C06 | `view #ID` | 把视角对准某模型 | 常配合 `zoom` 使用 |
| C07 | `preset publication(pub)` | 套用出版级出图预设 | ⚠️ 预设名称随版本不同，先确认本机可用列表 |
| C08 | `color(col) list` | 列出可用颜色名 | 用于统一配色 |
| C09 | `color(col) sel …` | 给当前选择上色 | 例：`color sel #F4A261` |

本项目的配色（参考 `interface_figures/*.cxc`）：

```text
colordef ab48    #F4A261     # 抗体-48
colordef ab107   #666666     # 抗体-107
colordef vp1     #6542B8     # VP1
colordef vp2_label #9E2F35   # VP2
colordef vp3_label #2F6B45   # VP3
```

> 同一批图件保持同一套 `colordef`，避免每张图重新配色。

---

## 5. 模型整理与坐标编辑

| 编号 | 原文写法 | 作用 | 说明 |
| --- | --- | --- | --- |
| C13 | `split (#ID)` | 把一个模型拆成多个子模型（按链等） | 拆分后 `#ID` 会顺延，注意后续选择 |
| C14 | `mmaker #ID to #ID` | 结构对齐（matchmaker） | ⚠️ 命令全称为 `matchmaker` |
| C15 | `combine #ID` | 合并模型 | ⚠️ 原文第 68 行另起 "Chimera" 段，属 Chimera 1.x 习惯；ChimeraX 侧请确认等价操作 |
| C16 | `combine` 多个 chain 组成新 model | 把多条链拼成一个新模型 | 见上条；拆分/合并前后都要复核编号 |
| C17 | `morph #ID,ID frames 40` | 生成两个构象之间的插值动画（40 帧） | 用于构象变化/柔性展示 |
| C19 | `rename #ID id #ID` | 修改模型编号 | 编号改变后脚本里所有 `#ID` 都要同步 |
| C20 | `rename #ID newname` | 给模型命名 | 便于 Models 面板辨认 |
| C54 | `renumber #1/d start 815` | 重新编号残基，从 815 开始 | 对应 GUI：Tools → Structure Editing → **Renumber Residues** |
| C55 | `changechains #1/d b` | 把 D 链改名为 b 链 | 对应 GUI：Tools → Structure Editing → **Change Chain IDs**；链号大小写敏感 |

> ⚠️ **顺序很重要**：先 `split`/`combine` 整理模型结构，再做 `renumber`/`changechains`；改名后所有选择表达式、`.cxc` 脚本、CSV 里的链号都需要同步更新。

---

## 6. 相互作用分析

### 6.1 界面残基

| 编号 | 原文写法 |
| --- | --- |
| C21 | `interfaces select #1.1 contacting #1.2 [ bothSides true \| false ] [ probeRadius rad ] [ areaCutoff interface-area ] [ interfaceResidueAreaCutoff res-area ]` |

参数说明：

| 参数 | 含义 |
| --- | --- |
| `#1.1` / `#1.2` | 参与界面的两个对象（⚠️ 链级子模型写法为 Chimera 习惯；ChimeraX 一般写 `#1/A contacting #1/D`） |
| `bothSides true/false` | 是否两侧都保留/选中 |
| `probeRadius rad` | 探针半径 |
| `areaCutoff interface-area` | 界面面积阈值 |
| `interfaceResidueAreaCutoff res-area` | 单残基界面面积阈值 |

典型用法：

```text
interfaces #1/A contacting #1/D bothSides true probeRadius 1.4
interfaces select #1/A contacting #1/D
```

### 6.2 相互作用判定的经验规则（原文要点）

- **疏水相互作用没有标准距离限定**：判断依据是疏水基团**连成一片**，而不是某个固定 Å 值。
- **氢键**取决于氨基酸的电性、是否能电离出 H（供体/受体与质子化状态），不能只看 N/O 距离。

> 这与仓库 `docs/analysis-workflow.md` 的立场一致：脚本给出的只是"候选氢键 / 候选疏水接触"，几何与化学合理性要在 ChimeraX 中复核。

### 6.3 二级结构

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C26 | `dssp` | 调用 DSSP 计算二级结构 |
| C24 | `setattr sel residue ss_id 1` | 给选中残基写入二级结构编号 |
| C25 | `setattr sel residue ss_type 1` | 设置二级结构类型：`1` = α-helix，`2` = β-sheet |

```text
dssp
sel #1/A:31-57
setattr sel residue ss_type 1
```

> 用途：统一二级结构注释、按 helix/sheet 上色、或修正 DSSP 与人工判断不一致的片段。

---

## 7. 密度图（cryo-EM map）处理

### 7.1 载入与等值面

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C33 | `volume all step 1` | 设置所有 map 的采样步长（step 1 = 全分辨率） |
| C34 | `tile` | 平铺显示多个模型/map 窗口 |
| C35 | `volume all level 0.02` | 设置所有 map 的等值面阈值（contour level） |

```text
open map.mrc
open model.pdb
volume all step 1
volume all level 0.02
```

> 阈值没有通用值：不同 map、不同滤波/锐化状态要用不同 level。记录数值并写进图注。

### 7.2 按 map 数值给表面着色

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C36 | `surface col→by volume data value` | 用 map 的数值给表面着色（局部分辨率/质量着色） |

判读要点（原文）：

- **蓝色 = 分辨率好**；配色**反向（reverse）**后，**最终分辨率对应绿色**，向两端衍生。

> ⚠️ 原文用箭头记录的是 GUI 操作路径；命令行等价通常为 `color sample #<map> #<surface>`（按 map 采样值着色）。实际命令名与色带方向请在本机版本确认。
> 这类"按局部分辨率着色"必须写明：用的是哪个 map、是否经过 sharpening、色带范围与方向。

### 7.3 颜色图例

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C39 | `Creat colorkey` | 生成颜色图例（color key） |

> ChimeraX 中为 `key` 命令；图例必须标注数值区间和单位。

### 7.4 裁剪、分割与 mesh

| 编号 | 原文写法 | 作用 | 说明 |
| --- | --- | --- | --- |
| C46 | 魔棒 - 容差 0，剪裁 | 用选择工具按"容差 0"精确裁剪表面/密度 | 容差 0 = 只取与点击处完全连通的部分 |
| C47 | 选择 Action → color red/other | 对选中部分上色 | ⚠️ `Action` 菜单为 Chimera 1.x 界面；ChimeraX 用 `color sel` |
| C48 | Tools → Color Zone：surface 为 mrc，color radius 2.5，split map 则存出了新 mrc | 以某结构为中心，按半径给附近 map 区域着色；split 后导出新的 mrc | `color radius 2.5` 为示例值；split 会生成独立 map 文件 |
| C49 | `Sel #1 & ~sel: hide` | 只保留选择部分，隐藏其余 | 常用于做局部特写 |
| C50 | (RGB 相同是灰色) 将新 mrc 为 mesh | 把新导出的 map 显示为网格（mesh） | 灰色 + mesh 是"背景密度"的常规表示 |
| C51 | Feature-surface and mesh option：选中 12 | 设置 surface 与 mesh 的显示选项 | 原文数字 `12` 为记录值，按实际面板确认 |
| C92 | `Side view` 美化 | 在侧视图中调整 map/model 的显示 | 见 §8 |

```text
sel #1/A:31,57 | #1/D:216,221
select ~sel
hide sel
```

> 裁剪后的局部表面会形成截断边缘；用于展示口袋/互补时，要说明表面的构建范围，避免把裁剪边界误读成天然凹槽（同 `docs/chimerax-figures.md`）。

---

## 8. 出图美化

| 编号 | 原文写法 | 作用 | 说明 |
| --- | --- | --- | --- |
| C40 | `Side view` | 打开侧视图 | 用于精确调整平面/朝向 |
| C41 | `Effects：描边` | 开启轮廓线效果 | ⚠️ 原文带问号，属待确认项 |
| C42 | `Multisample` 平滑处理 | 抗锯齿/超采样 | 与 `save ... supersample` 配合 |
| C43 | `Lighting: two-point` 对称；`intensity` 换成 `shininess`；取消反射 | 两点光照、调高光、关闭反射 | 让结构呈现"哑光"论文风格 |
| C44 | 调整 `brightness` 和 `contrast` | 亮度/对比度 | 最后一步微调 |
| C45 | Side view 里调正 → `orient` → `turn` | 先摆正再旋转 | `orient` 对齐主轴，`turn` 做细调 |
| C56 | `size #1-50 stickRadius 0.3` | 统一加粗键的半径 | `#1-50` 为模型范围写法，⚠️ 按本机语法确认 |
| C57 | `cartoon style width 1.5 thick 0.8` | 卡通模型线宽/厚度 | 与同组图件保持一致 |
| C58 | `graphics silhouettes true width 5` | 轮廓描边，宽 5 | 深色背景下尤其明显 |
| C59 | 减少 surface 描绘：`depthJump 0.03` | 降低表面细节出现的阈值，减少"碎片感" | 完整写法通常为 `set depthJump 0.03` |
| C60 | 描边：`graphics sel color black width 5` | 选择部分单独描边 | ⚠️ 原文简写，实际参数请核对 |
| C62 | `local` | 只保留当前选中模型参与显示/渲染 | 减少其他模型干扰，提速 |

综合推荐顺序：

```text
lighting soft
graphics silhouettes true width 3 color black
cartoon style width 1.5 thickness 0.8
size stickRadius 0.3
set depthJump 0.03
view (#1/A:31,57 | #1/D:216,221)
zoom 1.25
```

> 颜色不要只用红/绿区分；同组图件固定：背景、光照、描边宽度、cartoon 粗细、字体大小、画布比例。

---

## 9. 保存

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C10 | `save xxx.cxc / xxx.png pixelsize 0.0~[resolution]` | 保存会话脚本（`.cxc`）或图片（`.png`）；`pixelsize`/`resolution` 控制输出精度 |
| C12 | `show 疏水口袋 = sel → save → show sur` | 先把疏水口袋选中，保存一张，再显示表面 |

保存规范：

```text
save "/path/figures/48_B_salt_bridges.png" width 2400 height 2000 supersample 3
save "/path/scripts/48_B_salt_bridges.cxc"
```

- **每次出图同时保存 `.cxc`**，保证视角/选择/配色可重建。
- 文件名与 CSV 中的残基对一一对应（如 `D216-K57` → `48_B_salt_bridges`）。
- 发布前清除脚本中的本机绝对路径（现有 `.cxc` 全部写死 `/Users/nanyili/...`）。

---

## 10. 动画与录像

**前置条件（原文）**：脚本与结构文件放在同一文件夹；在 ChimeraX 中先把结构视角调整好，再打开脚本即可自动执行。

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C28 | `movie record supersample 3` | 开始录制，3 倍超采样 |
| C29 | `turn y 1 360 model #1 center #1` | 绕 y 轴转 360°，每帧 1°，以模型 1 为中心 |
| C30 | `wait 360` | 等待 360 帧渲染完成 |
| C31 | `movie stop` | 停止录制 |
| C32 | `movie encode ./zz.mp4 quality high` | 编码为 mp4，高质量 |

完整脚本：

```text
movie record supersample 3
turn y 1 360 model #1 center #1
wait 360
movie stop
movie encode ./zz.mp4 quality high
```

> `wait 360` 的数值必须与 `turn` 的总帧数匹配，否则会截断或空转。输出路径 `./zz.mp4` 是相对当前工作目录，脚本移动后要改。

---

## 11. 由结构生成模拟密度

| 编号 | 原文写法 | 作用 |
| --- | --- | --- |
| C61 | `molmap #1 3.5` | 由模型 1 生成 3.5 Å 分辨率的模拟 map |

```text
molmap #1 3.5
```

> 用途：把原子模型转成密度图，用于检查模型与实验 map 的贴合、或在没有 map 时做示意。`3.5` 为分辨率参数（Å），不是等值面阈值。

---

## 12. 覆盖核对表（原文没有漏项）

> 左列为原文行号，可回到原始笔记逐行对照。

| 原文行 | 编号 | 命令 / 记录内容 | 本笔记位置 |
| --- | --- | --- | --- |
| 6 | C01 | `sel #ID:n-n[atoms]` | §2 |
| 8 | C02 | `sel #ID/chain:a.a. atoms` | §2 |
| 10 | C03 | `sel #1/A: LEU 215` | §2 |
| 12 | C04 | `invert:` | §2 |
| 14 | C05 | `select ~sel & ##selected` | §2 |
| 16 | C06 | `view #ID` | §4 |
| 18 | C07 | `preset publication(pub)` | §4 |
| 20 | C08 | `color(col) list` | §4 |
| 22 | C09 | `color(col) sel …` | §4 |
| 24 | C10 | `save xxx.css/xxx.png pixelsize 0.0~[resolution]` | §9 |
| 26 | C11 | `show surfaces(sur)/cartoon(car)/atoms(ato)` | §3 |
| 28 | C12 | `show 疏水口袋 = sel → save → show sur` | §9 |
| 30 | C13 | `split (#ID)` | §5 |
| 32 | C14 | `mmaker #ID to #ID` | §5 |
| 34 | C15 | `combine #ID` | §5 |
| 36 | C16 | `combine` 多个 chain 组成新 model | §5 |
| 38 | C17 | `morph #ID,ID frames 40` | §5 |
| 40 | C18 | `transparency #ID 80` | §3 |
| 42 | C19 | `rename #ID id #ID` | §5 |
| 44 | C20 | `rename #ID newname` | §5 |
| 48 | C21 | `interfaces ...`（含 4 个可选参数） | §6.1 |
| 50 | C22 | 疏水相互作用无标准距离，连成一片即可 | §6.2 |
| 52 | C23 | 氢键与氨基酸电性、可电离 H 相关 | §6.2 |
| 57 | C24 | `setattr sel residue ss_id 1` | §6.3 |
| 58 | C25 | `setattr sel residue ss_type 1`（1=α, 2=β） | §6.3 |
| 59 | C26 | `dssp` | §6.3 |
| 61 | C27 | 脚本与结构同文件夹，调好结构再打开脚本 | §10 |
| 62 | C28 | `movie record supersample 3` | §10 |
| 63 | C29 | `turn y 1 360 model #1 center #1` | §10 |
| 64 | C30 | `wait 360` | §10 |
| 65 | C31 | `movie stop` | §10 |
| 66 | C32 | `movie encode ./zz.mp4 quality high` | §10 |
| 69 | C33 | `volume all step 1` | §7.1 |
| 70 | C34 | `tile` | §7.1 |
| 71 | C35 | `volume all level 0.02` | §7.1 |
| 73 | C36 | `surface col→by volume data value` | §7.2 |
| 74 | C37 | 蓝色 = 分辨率好；reverse | §7.2 |
| 75 | C38 | 最终分辨率为绿色，向两端衍生 | §7.2 |
| 76 | C39 | `Creat colorkey` | §7.3 |
| 78 | C40 | `Side view` | §8 |
| 79 | C41 | `Effects：描边` | §8 |
| 80 | C42 | `Multisample` 平滑 | §8 |
| 81 | C43 | `Lighting` two-point；intensity→shininess；取消反射 | §8 |
| 82 | C44 | 调 `brightness` / `contrast` | §8 |
| 83 | C45 | Sideview 调正 → `orient` → `turn` | §8 |
| 84 | C46 | 魔棒 - 容差 0，剪裁 | §7.4 |
| 86 | C47 | Action → color red/other | §7.4 |
| 87 | C48 | Tools Color Zone：mrc、radius 2.5、split map 存新 mrc | §7.4 |
| 89 | C49 | `Sel #1 & ~sel: hide` | §7.4 |
| 90 | C50 | RGB 相同 = 灰色；新 mrc → mesh | §7.4 |
| 91 | C51 | Feature-surface and mesh option：选中 12 | §7.4 |
| 92 | C52 | Side view 美化（重复提及） | §8 |
| 94 | C53 | `local` | §8 |
| 97 | C54 | `renumber #1/d start 815` | §5 |
| 98 | C55 | `changechains #1/d b` | §5 |
| 100 | C56 | `size #1-50 stickRadius 0.3` | §8 |
| 101 | C57 | `cartoon style width 1.5 thick 0.8` | §8 |
| 102 | C58 | `graphics silhouettes true width 5` | §8 |
| 104 | C59 | `depthJump 0.03` | §8 |
| 107 | C60 | `graphics sel color black width 5` | §8 |
| 110 | C61 | `molmap #1 3.5` | §11 |

**统计**：原文 109 行 → 61 条命令/操作记录，全部收录。第 54 行的图片已嵌入 §1.1。

---

## 13. 待核实与易错点

| 项 | 问题 | 建议 |
| --- | --- | --- |
| C05 `##selected` | Chimera 1.x 的选择集写法 | 在 ChimeraX 中改用 `~sel` |
| C07 `preset publication` | 预设名随版本变化 | 打开 `preset` 列表确认，或逐项设置 `lighting`/`graphics` |
| C15 `combine` | 原文归在 "Chimera" 段落 | ChimeraX 侧确认等价命令 |
| C21 `#1.1` | 链级子模型编号为 Chimera 写法 | ChimeraX 用 `#1/A` |
| C36 `surface col→by volume` | 箭头是 GUI 路径记录 | 命令行多为 `color sample`，按版本核对 |
| C47 `Action` 菜单 | Chimera 1.x 界面 | ChimeraX 用 `color sel` |
| C56 `size #1-50` | 模型范围写法 | 按本机语法确认是否为 `#1-50` 或逐个模型 |
| C60 `graphics sel color ...` | 原文简写 | 核对是否应为 silhouettes 的 color/width 参数 |

### 通用纪律

- [ ] 每条命令执行后看 **Log**，不要只看画面。
- [ ] 改动 `#ID` / 链号 / 残基号后，同步更新选择表达式、`.cxc`、CSV 和图注。
- [ ] 等值面阈值、map 来源、锐化/滤波状态、色带方向必须记录。
- [ ] 图注写"候选/putative"，距离虚线只证明几何接近，不证明能量贡献。

---

## 14. 与本仓库工作流的衔接

| 本笔记阶段 | 对应仓库文档 |
| --- | --- |
| 打开结构、确认链/编号 | [docs/analysis-workflow.md](../antibody-antigen-interface-workflow/docs/analysis-workflow.md) §0 |
| 界面残基（`interfaces`） | [docs/analysis-workflow.md](../antibody-antigen-interface-workflow/docs/analysis-workflow.md) §2–3 |
| CDR/IMGT 映射后的图件标注 | [docs/cdr-hotspot-mapping.md](../antibody-antigen-interface-workflow/docs/cdr-hotspot-mapping.md) |
| 出图分层与解释边界 | [docs/chimerax-figures.md](../antibody-antigen-interface-workflow/docs/chimerax-figures.md) |
| 可复制模板 | [templates/interface_figure_template.cxc](../antibody-antigen-interface-workflow/templates/interface_figure_template.cxc) |
