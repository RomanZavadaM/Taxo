# Taxo 管理指南

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-08：** **Stable/Latest = v10.29-r1**，精确源 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，8 个名称整洁的 Stable 资产。**Current Test = v10.29-r3**，不可变精确源 `8aaf225787548759f9e2c31416a16d9e1c809159`，8 个资产，prerelease=true；START **1968/1968 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS；publisher #48076529394 / run #153 SUCCESS。r3 是 Issue #290 的一个小型、保持行为不变的拆分：将 `monthly_shift_report_filename`、`_monthly_shift_print_cell`、`_split_month_days_a4` 从 `main.py` 移至 `src/taxo/monthly_shift_values.py`；`main.py` 从 15,120 行降至 15,057 行。UI、DB/schema、plan/fact、计算与报表内容、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

工作空间包含所有可变数据，并与程序文件分离。可以使用本地、SMB/NAS 或同步文件夹，但根据工作空间锁同一时间只能由一个 Taxo 实例占用。

云同步文件夹不要在两台电脑上同时工作。

使用定期轻量备份和周期性完整副本。升级、大批量登记导入或批量修改前必须备份。恢复时要验证数据库和托管文件的实际字节，而不仅是路径。

更新程序不会替换工作空间。更新后检查启动、工作空间、人员、车辆文档、考勤、文档目录和备份。

10.27-r3 将 UI locale 保存为设置；切换语言不会迁移或翻译数据库。

只使用官方 GitHub Release，并核对 SHA-256。Windows/Win7 包在发布前经过恶意软件与完整性检查。新依赖必须符合许可证政策；禁止 PyMuPDF/fitz。

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
