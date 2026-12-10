# 故障排除

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-10：** **Stable/Latest = v10.29-r8**，不可变精确源 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`，8 个名称整洁的 Stable 资产，prerelease=false，GitHub Latest。**上一 Stable / rollback = v10.29-r1**。目前没有更新的 Current Test。Stable promotion publisher #48631111429 / run #159 SUCCESS；tag 和 product source 均未移动，产品未重新构建。Exact-source START **2007/2007 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS。r8 是保持行为不变的 Issue #290 步骤；UI、DB/schema、plan/fact、计算/报告、storage/backup、正式表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

**Taxo 无法启动：** 确认完整安装/解压；不要在 ZIP 内运行 START.bat。

**工作空间无法打开：** 检查路径、写权限和锁。同步文件夹应等待同步完成并避免并行使用。

**文档副本缺失：** 数据库中的路径并不能证明文件字节仍存在。检查托管存储和可靠的完整备份；如果原始文件和备份都没有，就无法自动重建原文件。

**报表没有实际数据：** 计划与实际不同。录入/确认实际，或明确选择允许使用计划的报表选项。

**语言没有改变：** 10.27-r3 在重新启动后应用已保存语言。

**安装程序语言错误：** 重新启动安装程序并从 8 种语言中选择。应用语言需要在 Taxo 内单独选择。

更新后请检查启动、工作空间、人员角色、车辆文档、考勤日、文档目录和备份/恢复。

## Windows Defender / SmartScreen

仅从官方 Stable release 下载可运行构建，并用 `SHA256SUMS_v10_29_r8.txt` 核对 SHA-256。不要全局关闭 Defender 或 SmartScreen。如果 Windows 阻止或隔离文件，请先核对 checksum，并查看 **Windows 安全中心 → 保护历史记录**。只有在文件来自官方 release 且校验通过时才考虑绕过 SmartScreen 警告；SHA-256 不一致时不要运行。

## macOS 阻止应用运行

完整解压 ZIP。如果 Gatekeeper 阻止 `Taxo.app`，先确认软件包来自官方 Stable release 且 checksum 一致，然后使用 **Control-click → Open** 或 **System Settings → Privacy & Security → Open Anyway**。不要全局关闭 macOS 安全保护。

## 移动了 portable 文件夹或数据看起来丢失

移动程序文件夹不应移动或删除单独存放的 workspace。移动后如果看到空数据库，不要重新录入数据，先检查当前选择的 workspace。将数据迁移到另一台电脑时，请使用 **Full copy / transfer**。

## Backup 无法打开或 restore 失败

不要把 backup 手工解压到正在使用的 workspace 上，也不要单独替换 SQLite 文件。请通过 Taxo 恢复到新的/空的文件夹。如果归档损坏、完整性检查失败或缺少必要的受管文件，请停止并使用另一份已验证的 backup；Taxo 会明确报告此类缺失，而不是隐藏它们。

## Logs 与可安全提供的诊断信息

技术日志位于 workspace 的 `Logs` 文件夹；发生错误时也请检查 `Taxo_errors.log`。通常提供 Taxo 版本、操作系统/架构、准确步骤、错误文本/截图以及相关 log 文件即可诊断。不要在公开 issue 中上传实际工作 SQLite 数据库、扫描件或含个人信息的文档。


## Stable 10.29-r8 — 更新

- Stable/Latest 为 **v10.29-r8**，exact product source 为 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- GitHub 上的 Stable asset 文件名使用整洁的 `Taxo_v10_29_r8_...` 格式，但已发布的 **portable ZIP** 解压后，顶层文件夹名称中仍包含 `candidate_r8`。这是最终 release-readiness 审核发现的 10.29-r8 已知打包问题；`Taxo.exe` / `Taxo.app` 本身仍报告版本 10.29-r8。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r8 不需要数据迁移。
