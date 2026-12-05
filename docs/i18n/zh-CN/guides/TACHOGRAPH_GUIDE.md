# 行车记录仪指南

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-05：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r7**，exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`，共 8 个 assets；START 1929/1929、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47552575001 SUCCESS。r7 使 **“分区”** 菜单与人员 navigation 保持一致：普通 navigation 仅保留 **“员工”** → 登记这一条 canonical route；重复的 **“工时表”** 和 **“驾驶员排班”** section entry 仅从该菜单移除，legacy/core/service route 和实际功能仍可通过员工/compatibility route 使用。DB/schema、plan/fact、计算、storage/backup、报表内容、文件名 helper 和官方表单均未改变。
<!-- TAXO_RELEASE_STATE_END -->

Taxo 将模拟行车记录仪纸盘扫描件作为独立来源域处理。

流程：选择驾驶员/车辆/日期 → 添加或打开扫描件 → 自动识别仅作为候选 → 人工检查/编辑区间 → 确认 → 用于报表/统计。

扫描件以稳定记录 ID 保存；统一文档目录只读显示，并可跳转到准确的行车记录仪记录。

自动识别本身不是已确认事实。在用于工作时间分析前，必须由负责人员核对。行车记录仪数据库和扫描文件按照现有备份规则纳入备份。


## 数据与界面语言

切换 Taxo 的界面语言只改变按钮、标题、提示和其他屏幕显示。驾驶活动、工作状态、运输配置以及数据库中保存的规范业务值仍保持原有的乌克兰语值，因此不会因为选择简体中文而改写历史记录、计划/实际数据或用户文件。

官方乌克兰语输出表单也不会被静默翻译。需要其他语言的说明或工作界面时，可使用相应界面语言，但归档、恢复、审计和业务判断继续使用既有的规范数据。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 相比 v10.27-r4，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
