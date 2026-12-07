# 快速开始 — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** **Stable/Latest = v10.29-r1**，exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，保持相同的 8 个 canonical assets。START **1949/1949 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS。Test publisher #47823128673 与 Stable promotion publisher #47826029577 均 SUCCESS；promotion 未 rebuild、未移动 tag，并复用同一 tag/source/assets。Previous Stable / rollback 为 **v10.28-r3**。r1 恢复顶层直接入口 **工时表 / 排班 / 报表**，同时保留 **员工 → 登记 / 计划 / 工时表 / 报表**作为附加路径。DB/schema、plan/fact、storage/backup 和官方表单均未改变。Issues #164/#556 继续 OPEN，用于更广泛的人工 UX 验收。
<!-- TAXO_RELEASE_STATE_END -->


Windows 提供 Setup 和 Portable；Windows 7 SP1 x64 使用专用 Windows7_x64 包；macOS 提供 arm64/x86_64 包。START.bat 主要用于源码测试。不要直接在 ZIP 中运行 START.bat，应先完整解压。

首次启动时请选择独立工作空间，例如 `TaxoData`。数据库、文档、扫描件、备份、Output 和日志均保存在其中。

建议按以下顺序填写：企业 → 员工/驾驶员 → 车辆 → 路线 → 文档编号 → 排班 → 工作时间。在正式使用、大批量修改或升级之前建立备份。

Stable 10.29-r1 支持乌克兰语、英语、德语、西班牙语、法语、韩语、日语和简体中文。在菜单中选择**语言**，选择会保存并在重新启动后生效。本地化只改变显示文本，不会改写工作数据或官方乌克兰语输出表单。

SMB/NAS 必须遵守工作空间锁。OneDrive/Dropbox/Google Drive：先关闭第一台电脑的 Taxo，等待同步完成，再在第二台电脑打开。

升级后请检查启动、工作空间、一个人员角色、一个考勤日、一份车辆文档、文档目录以及备份/恢复。

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
