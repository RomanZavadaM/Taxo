# 运营与 STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-08：** **Stable/Latest = v10.29-r1**，精确源 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，8 个名称整洁的 Stable 资产。**Current Test = v10.29-r3**，不可变精确源 `8aaf225787548759f9e2c31416a16d9e1c809159`，8 个资产，prerelease=true；START **1968/1968 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS；publisher #48076529394 / run #153 SUCCESS。r3 是 Issue #290 的一个小型、保持行为不变的拆分：将 `monthly_shift_report_filename`、`_monthly_shift_print_cell`、`_split_month_days_a4` 从 `main.py` 移至 `src/taxo/monthly_shift_values.py`；`main.py` 从 15,120 行降至 15,057 行。UI、DB/schema、plan/fact、计算与报表内容、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

运营工作区包括路线、驾驶员–车辆配对、路单、命令和准备文档。

命令可以包含多名员工/多辆车辆和明确配对，参与人员可编辑。企业流程规定纸质签字为准时，纸质原件仍是主要依据。

路单是由计划/路线数据生成的输出文档，支持日期导航、跨日路线、计划/实际里程、人员/车辆分配和文档警告。

STOIR 保存维护/维修事实以及独立维修申请。附加到事件/申请的真实文件会复制到 `Data/STOIRDocuments`，并与准确车辆和业务记录关联。原始用户文件不会被移动/删除；系统检查大小、哈希和工作空间路径边界。完整备份包含文件及元数据。


## 数据与语言边界

界面语言只改变屏幕上的说明、按钮和标题。维修事件、申请状态、车辆资料、里程数据以及附加文件仍使用原有的规范业务值和存储规则；切换语言不会改写数据库、用户文件或历史记录。需要打印或归档的官方乌克兰语材料也不会被静默翻译。

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
