# 快速开始 — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-04：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r4**，exact product source `2e08336a507d2599d666b3354870964e8a7f40df`，共 8 个 assets；START 1918/1918、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS。r4 仅为架构调整：duration-value helper 移到 `src/taxo/duration_values.py`；用户行为、DB/schema、plan/fact、storage/backup、用户数据和官方乌克兰语输出均未改变。
<!-- TAXO_RELEASE_STATE_END -->

日常工作请使用 **Stable/Latest 10.28-r3**。Current Test 为 v10.28-r4，Stable/Latest 仍为 v10.28-r3。

Windows 提供 Setup 和 Portable；Windows 7 SP1 x64 使用专用 Windows7_x64 包；macOS 提供 arm64/x86_64 包。START.bat 主要用于源码测试。不要直接在 ZIP 中运行 START.bat，应先完整解压。

首次启动时请选择独立工作空间，例如 `TaxoData`。数据库、文档、扫描件、备份、Output 和日志均保存在其中。

建议按以下顺序填写：企业 → 员工/驾驶员 → 车辆 → 路线 → 文档编号 → 排班 → 工作时间。在正式使用、大批量修改或升级之前建立备份。

Stable 10.28-r3 支持乌克兰语、英语、德语、西班牙语、法语、韩语、日语和简体中文。在菜单中选择**语言**，选择会保存并在重新启动后生效。本地化只改变显示文本，不会改写工作数据或官方乌克兰语输出表单。

SMB/NAS 必须遵守工作空间锁。OneDrive/Dropbox/Google Drive：先关闭第一台电脑的 Taxo，等待同步完成，再在第二台电脑打开。

升级后请检查启动、工作空间、一个人员角色、一个考勤日、一份车辆文档、文档目录以及备份/恢复。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 相比 v10.28-r3，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
