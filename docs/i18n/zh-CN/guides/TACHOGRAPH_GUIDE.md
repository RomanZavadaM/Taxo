# 行车记录仪指南

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-08：** **Stable/Latest = v10.29-r1**，精确源 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，8 个名称整洁的 Stable 资产。**Current Test = v10.29-r3**，不可变精确源 `8aaf225787548759f9e2c31416a16d9e1c809159`，8 个资产，prerelease=true；START **1968/1968 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS；publisher #48076529394 / run #153 SUCCESS。r3 是 Issue #290 的一个小型、保持行为不变的拆分：将 `monthly_shift_report_filename`、`_monthly_shift_print_cell`、`_split_month_days_a4` 从 `main.py` 移至 `src/taxo/monthly_shift_values.py`；`main.py` 从 15,120 行降至 15,057 行。UI、DB/schema、plan/fact、计算与报表内容、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

Taxo 将模拟行车记录仪纸盘扫描件作为独立来源域处理。

流程：选择驾驶员/车辆/日期 → 添加或打开扫描件 → 自动识别仅作为候选 → 人工检查/编辑区间 → 确认 → 用于报表/统计。

扫描件以稳定记录 ID 保存；统一文档目录只读显示，并可跳转到准确的行车记录仪记录。

自动识别本身不是已确认事实。在用于工作时间分析前，必须由负责人员核对。行车记录仪数据库和扫描文件按照现有备份规则纳入备份。


## 数据与界面语言

切换 Taxo 的界面语言只改变按钮、标题、提示和其他屏幕显示。驾驶活动、工作状态、运输配置以及数据库中保存的规范业务值仍保持原有的乌克兰语值，因此不会因为选择简体中文而改写历史记录、计划/实际数据或用户文件。

官方乌克兰语输出表单也不会被静默翻译。需要其他语言的说明或工作界面时，可使用相应界面语言，但归档、恢复、审计和业务判断继续使用既有的规范数据。

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
