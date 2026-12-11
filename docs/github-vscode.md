# 首次用 VS Code 发布到 GitHub

## 准备

1. 注册并登录 GitHub；安装 Git（终端运行 `git --version` 应能显示版本）。
2. 在 VS Code 安装官方 **GitHub Pull Requests and Issues** 扩展；点击左下角 Accounts 图标登录 GitHub。
3. 在 VS Code 选择 **File → Open Folder…**，打开本仓库文件夹 `antibody-antigen-interface-workflow`。

## 在 VS Code 中创建并上传仓库

1. 点击左侧 **Source Control** 图标；若出现 **Initialize Repository**，点击它。
2. 展开 Changes，逐个检查待提交文件。`.gitignore` 默认忽略 `data/`、`results/`、PDB/mmCIF、map 和 ChimeraX session；PNG/SVG 并非全局忽略，因此只提交已获准公开且确实需要的图件。不要因为文件未出现在 Changes 就假设其已被妥善脱敏。
3. 在 Message 输入框填写首次提交信息，例如 `Initial interface analysis workflow`，点击 **Commit**。首次可能要求设置 Git 的姓名和邮箱，按提示填写科研署名邮箱即可。
4. 点击 **Publish Branch** 或 **Publish to GitHub**；输入仓库名，例如 `antibody-antigen-interface-workflow`。
5. 选择 **Private**（推荐：结构尚未公开或含未发表数据）或 **Public**（确定所有内容可公开时）。确认发布。

发布成功后，VS Code 会在右下角显示同步状态，浏览器可打开 GitHub 仓库页面。

## 日常更新（四步）

每次修改后：Source Control 查看改动 → 写清楚本次改动的 Message → **Commit** → **Sync Changes**。`Commit` 是保存一个本地版本；`Sync Changes` 才把它上传到 GitHub。

## 发布前检查

不要上传未公开 PDB/map、患者或受试者信息、API token、密码、`.venv`、ChimeraX session 或含本机绝对路径的脚本。被 `.gitignore` 忽略的文件仍然保留在本地；不要使用 `git add -f` 绕过忽略规则，除非已明确核实公开许可和数据范围。需要发布结构/大文件时，先确认数据许可和仓库策略，再选择经批准的数据仓库或 Git LFS；普通 GitHub 仓库单个文件限制为 100 MB。

若要随仓库发布最终图片，优先使用单独的 `figures/` 或 `docs/images/` 目录，只放精选的、可公开的最终图，并检查图片元数据和图中标注。不要把本机的整套 `interface_figures/`、中间产物或原始实验数据复制进仓库。
