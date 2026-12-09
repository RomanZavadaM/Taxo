# 人员管理

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-09：** **Stable/Latest = v10.29-r1**，精确源 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，8 个名称整洁的 Stable 资产。**Current Test = v10.29-r7**，不可变精确源 `37746c603665ba10be3bd238f595f7d832c35753`，8 个资产，prerelease=true；START **1999/1999 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS；publisher #48409222176 / run #157 SUCCESS。r7 是 Issue #290 的一个小型、保持行为不变的拆分：将 `_extract_date_from_ui`、`_apply_date_to_ui`、`ctrl_shortcut_action` 从 `main.py` 移至 `src/taxo/ui_input_values.py`；`main.py` 从 15,004 行降至 14,968 行。UI、DB/schema、plan/fact、计算与报表、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->



## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
