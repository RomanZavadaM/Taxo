# 故障排除

<!-- TAXO_RELEASE_STATE_START -->
> **[稳定版 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [上一版本 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

如果文件已保存但未能打开，请检查消息中的路径。从相应文件夹打开文件，或在报告窗口中重试。

在车辆证件报告中选择 PDF 或 Excel 并保存。点击“打开最新文件”可重新打开当前窗口中最后一次成功保存的文件。切换格式或取消保存后，仍可打开该文件。

修改路线、保养、维修表单或行驶记录仪时间段后，关闭窗口或取消时会提示确认。选择“否”继续编辑，选择“是”放弃更改。

更新前请备份工作文件夹。数据库结构未变，无需迁移数据。

- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。

**Taxo 无法启动：** 确认完整安装/解压；不要在 ZIP 内运行 START.bat。

**工作空间无法打开：** 检查路径、写权限和锁。同步文件夹应等待同步完成并避免并行使用。

**文档副本缺失：** 数据库中的路径并不能证明文件字节仍存在。检查托管存储和可靠的完整备份；如果原始文件和备份都没有，就无法自动重建原文件。

**报表没有实际数据：** 计划与实际不同。录入/确认实际，或明确选择允许使用计划的报表选项。

**语言没有改变：** 10.27-r3 在重新启动后应用已保存语言。

**安装程序语言错误：** 重新启动安装程序并从 8 种语言中选择。应用语言需要在 Taxo 内单独选择。

更新后请检查启动、工作空间、人员角色、车辆文档、考勤日、文档目录和备份/恢复。

## Windows Defender / SmartScreen

仅从官方 Stable release 下载可运行构建，并用 `SHA256SUMS_v10_29_r9.txt` 核对 SHA-256。不要全局关闭 Defender 或 SmartScreen。如果 Windows 阻止或隔离文件，请先核对 checksum，并查看 **Windows 安全中心 → 保护历史记录**。只有在文件来自官方 release 且校验通过时才考虑绕过 SmartScreen 警告；SHA-256 不一致时不要运行。

## macOS 阻止应用运行

完整解压 ZIP。如果 Gatekeeper 阻止 `Taxo.app`，先确认软件包来自官方 Stable release 且 checksum 一致，然后使用 **Control-click → Open** 或 **System Settings → Privacy & Security → Open Anyway**。不要全局关闭 macOS 安全保护。

## 移动了 portable 文件夹或数据看起来丢失

移动程序文件夹不应移动或删除单独存放的 workspace。移动后如果看到空数据库，不要重新录入数据，先检查当前选择的 workspace。将数据迁移到另一台电脑时，请使用 **Full copy / transfer**。

## Backup 无法打开或 restore 失败

不要把 backup 手工解压到正在使用的 workspace 上，也不要单独替换 SQLite 文件。请通过 Taxo 恢复到新的/空的文件夹。如果归档损坏、完整性检查失败或缺少必要的受管文件，请停止并使用另一份已验证的 backup；Taxo 会明确报告此类缺失，而不是隐藏它们。

## Logs 与可安全提供的诊断信息

技术日志位于 workspace 的 `Logs` 文件夹；发生错误时也请检查 `Taxo_errors.log`。通常提供 Taxo 版本、操作系统/架构、准确步骤、错误文本/截图以及相关 log 文件即可诊断。不要在公开 issue 中上传实际工作 SQLite 数据库、扫描件或含个人信息的文档。
