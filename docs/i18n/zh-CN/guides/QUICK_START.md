# 快速开始 — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-05：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r6**，exact product source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`，共 8 个 assets；START 1924/1924、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47541771131 SUCCESS。r6 移除人员模块重复的顶层入口：只保留一个可见的 **“员工”** 入口，内部提供 **登记 / 计划 / 工时表 / 报表** 导航；驾驶员排班仍可通过 员工 → 计划 打开。legacy/core/service route 均保留。DB/schema、plan/fact、计算、storage/backup、报表内容、文件名 helper 和官方表单均未改变。
<!-- TAXO_RELEASE_STATE_END -->

日常工作请使用 **Stable/Latest 10.28-r3**。Current Test 为 v10.28-r6，Stable/Latest 仍为 v10.28-r3。

Windows 提供 Setup 和 Portable；Windows 7 SP1 x64 使用专用 Windows7_x64 包；macOS 提供 arm64/x86_64 包。START.bat 主要用于源码测试。不要直接在 ZIP 中运行 START.bat，应先完整解压。

首次启动时请选择独立工作空间，例如 `TaxoData`。数据库、文档、扫描件、备份、Output 和日志均保存在其中。

建议按以下顺序填写：企业 → 员工/驾驶员 → 车辆 → 路线 → 文档编号 → 排班 → 工作时间。在正式使用、大批量修改或升级之前建立备份。

Stable 10.28-r3 支持乌克兰语、英语、德语、西班牙语、法语、韩语、日语和简体中文。在菜单中选择**语言**，选择会保存并在重新启动后生效。本地化只改变显示文本，不会改写工作数据或官方乌克兰语输出表单。

SMB/NAS 必须遵守工作空间锁。OneDrive/Dropbox/Google Drive：先关闭第一台电脑的 Taxo，等待同步完成，再在第二台电脑打开。

升级后请检查启动、工作空间、一个人员角色、一个考勤日、一份车辆文档、文档目录以及备份/恢复。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 在 10.28 系列中，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
