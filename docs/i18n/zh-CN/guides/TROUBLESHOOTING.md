# 故障排除

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-09：** **Stable/Latest = v10.29-r1**，精确源 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，8 个名称整洁的 Stable 资产。**Current Test = v10.29-r6**，不可变精确源 `637356e7c5df694d68f4119e2231e696a8887308`，8 个资产，prerelease=true；START **1990/1990 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS；publisher #48389929945 / run #156 SUCCESS。r6 是 Issue #290 的一个小型、保持行为不变的拆分：将 `format_hours`、`_month_export_items`、`_default_export_day_type` 从 `main.py` 移至 `src/taxo/report_export_values.py`；`main.py` 从 15,018 行降至 15,004 行。UI、DB/schema、plan/fact、计算与报表内容、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

**Taxo 无法启动：** 确认完整安装/解压；不要在 ZIP 内运行 START.bat。

**工作空间无法打开：** 检查路径、写权限和锁。同步文件夹应等待同步完成并避免并行使用。

**文档副本缺失：** 数据库中的路径并不能证明文件字节仍存在。检查托管存储和可靠的完整备份；如果原始文件和备份都没有，就无法自动重建原文件。

**报表没有实际数据：** 计划与实际不同。录入/确认实际，或明确选择允许使用计划的报表选项。

**语言没有改变：** 10.27-r3 在重新启动后应用已保存语言。

**安装程序语言错误：** 重新启动安装程序并从 8 种语言中选择。应用语言需要在 Taxo 内单独选择。

更新后请检查启动、工作空间、人员角色、车辆文档、考勤日、文档目录和备份/恢复。

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
