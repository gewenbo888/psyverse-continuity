# Psyverse Continuity · 工作室恢复工具

**Psyverse Continuity 是一套离线保存和恢复创作流程的开源工具。** 30 张中英双语任务卡写明每项工作的目标、所需材料和验收方法。更换 AI 工具、账号或设备时，创作团队用一个 U 盘就能把工作方法交给下一位接手人。

[English](README.md) · [架构与长期规划](ARCHITECTURE.md) · [社区治理](GOVERNANCE.md) · [MIT 许可证](LICENSE)

[下载 v0.2.1 离线包](https://github.com/gewenbo888/psyverse-continuity/releases/download/v0.2.1/psyverse-continuity-v0.2.1-offline.zip) · [SHA-256 校验值](https://github.com/gewenbo888/psyverse-continuity/releases/download/v0.2.1/SHA256SUMS.txt) · [最新稳定版](https://github.com/gewenbo888/psyverse-continuity/releases/latest)

## 可以恢复哪些内容？

恢复包包含公开的任务说明和暂停的任务计划。所有任务保持暂停，不会自动发布。个人稿件、聊天记录和媒体文件需要单独备份。

**先试一张卡。** 解压离线包，在本机打开 `index.html`，搜索“连续性审校”。[第 23 号卡](https://github.com/gewenbo888/psyverse-continuity/blob/04b2787efde8e696d8f62c21908bf12f062a234d/tasks.json#L275-L290)列出了剪辑师要检查的分镜时间码、字幕和声音提示。可以切换语言，保存一份 Markdown 任务单。

**一次下载多张卡**。筛选后选择“打包当前 … 张卡 · ZIP”，即可将当前语言的全部匹配结果保存为单个压缩包。连续单独导出时，一秒内前四次正常请求下载，后续卡片进入待保存列表。切换语言时保留选择，同名文件只保留一份。请在刷新或关闭前点击“保存待下载 ZIP”。卡片压缩包仅用于阅读，完整恢复包仍由 Python 工具导出。

## 三种用法

1. **只有浏览器**。下载并解压仓库，在本机打开 `index.html`。支持中英文、搜索、分类和 Markdown 下载。页面只用内置脚本，无外部依赖。直接在代码托管页点击文件可能只看到源码。
2. **有 Python 3.10 或更高版本**。在仓库根目录执行下面的演练。无需安装第三方包、注册账号或连接模型。
3. **有自己的工具或团队**。选一张任务卡，连同经过授权的输入交给人工或本地模型。作品另存私有目录，记录版本、来源、验收结果、未决问题与下一步。先把一个任务做通，再考虑接入自己的调度器。

```sh
python3 -B studio.py check
python3 -B studio.py card 23
python3 -B studio.py due 2030-01-01T09:20
python3 -B studio.py demo
python3 -B studio.py export ../studio-drill
python3 -B studio.py verify ../studio-drill
python3 -B -m unittest -v
```

v0.2.1 演练会生成 35 个文件。校验通过时显示 `OK | verify | 30 paused cards and supporting files`。

| 指令 | 预期结果 |
|---|---|
| check | 核对编号、依赖、隔离范围、双语字段、计划时间和离线页面 |
| card 23 | 输出一张改编审校任务单，有目标、输入、验收与交接要求 |
| due | 按 UTC+8 预览该分钟匹配的任务，不创建定时器 |
| demo | 模拟同一作品改名、修订和观察期复盘。未知用 null 表示，确实观测到的零保留为 0 |
| export | 在新目录生成 30 张双语任务卡、暂停的 JSON 计划、离线页面、模拟结果、许可证和文件清单。拒绝覆盖现有目录 |
| verify | 与可信版本逐文件比对，发现缺失、额外、改动或链接文件就报错。请将自己的作品另存 |
| unittest | 在临时目录模拟配置错误与文件损坏，不连接任何线上账号 |

## 换设备、账号或模型

v0.2.1 可验证原版 v0.1.0、v0.2.0 和当前版本的完整导出包。因离线页面已更新，v0.2.0 工具无法验证新版导出包。若要使用 30 项，请保留旧目录，在新目录重新导出。导入计划时先检查版本，遇到空的 `cron` 字段请保持手动模式。

1. 分开保存可信源码和导出目录。换机后在可信源码目录运行上面的 `check` 和 `verify`，通过后再打开包内页面。当前包应显示 30 张，原版 v0.1.0 应显示 26 张。26 张的旧包用源码中的 `legacy-26.json` 核对。若需要新卡，另建目录导出。
2. 用 27 系统审计核对缺项，用 28 授权反馈排除无授权材料。按 29 恢复演练让接手人复述一张卡的输入、验收和下一步。可用 30 获客评审的模拟数据检验交接，甲为 5%，乙未知。
3. 新计划格式为 `psyverse-continuity/2`。27–30 仅供人工使用，`cron` 为 `null`，不参与时间预览。交接笔记另存。校验失败就停止，从可信副本重新复制，不要重写清单。

## 从一次具体合作开始

公益图书馆想用短片解释一个统计误区。研究者用 02 号卡留下数据来源，创作者用 06 号卡做短片，23 号检查字幕和音轨。21 号登记版本与授权，24 号只起草渠道方案。只有确认真实上线且观察期已满，25 号才能统计相应效果。26 号周报将真实使用与模拟测试分开。

任务卡描述工作方法。生成卡片不会自动生成视频、恢复原有对话、绑定平台账号或执行投放。04 和 14 只使用虚构数据，其他任务不引用它们。所有计划默认关闭。禁止把身份凭据、私人记忆、未公开的稿件或客户数据提交到此库。

## GitHub 无法访问时

在已审查、只含公共资料且拥有本地 main 分支的仓库中制作离线包。将包存到独立介质，将可信提交号另行保管。

```sh
git rev-parse HEAD
git bundle create ../continuity.bundle main
git bundle verify ../continuity.bundle
git clone -b main ../continuity.bundle ../restored-kit
cd ../restored-kit
git rev-parse HEAD
```

先比对两个提交号，再从新目录运行上面的恢复演练。命令中的导出目录请用新名字。文件摘要用于比对可信基准，不能单独证明来源。Git 包只含指定分支可达的已提交历史。未提交的修改、外置媒体、托管平台上的议题、私人资料和管理权限都要另做恢复安排。

## 如何引用 v0.2.1

Psyverse Continuity contributors. (2026 年 12 月 19 日). *Psyverse Continuity* ([v0.2.1](https://github.com/gewenbo888/psyverse-continuity/releases/tag/v0.2.1)). MIT. [CITATION.cff](CITATION.cff) 提供可供程序读取的引用信息和该版本的提交号。

## 修改和贡献

兼容性检查会比对原版 01–26 号卡的内容和计划时间。如需个性化，请另存工作副本。保留可信的 `legacy-26.json`，避免覆盖旧版校验依据。

修改 [tasks.json](tasks.json) 后按 [英文指南](README.md#adapt-and-contribute) 重建页面并测试。五字段示例只支持每日、每周、整点或半小时等有限表达式。编号引用只能向前。提交时带一个虚构输入、可复现结果和适用限制。MIT 适用于本仓库的原创工具和资料，其他作品按各自授权处理。
