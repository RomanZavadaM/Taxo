# 故障排除

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-08：** **Stable/Latest = v10.29-r1**，exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，包含 8 个采用干净文件名的 Stable assets。**Current Test = v10.29-r2**，exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`，8 assets，prerelease=true；exact-source START **1961/1961 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS，publisher #48036247867 SUCCESS。r2 是 Issue #290 的有限、保持行为不变的架构步骤：将 `MONTH_NAMES_UA`、`fmt_date`、`month_dates`、`month_name_ua` 从 `main.py` 移至 `src/taxo/calendar_values.py`；`main.py` 从 15,141 行降至 15,120 行。UI、DB/schema、plan/fact、报表、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 继续保持 OPEN。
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
