# 行车记录仪指南

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-10：** **Stable/Latest = v10.29-r8**，不可变精确源 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`，8 个名称整洁的 Stable 资产，prerelease=false，GitHub Latest。**上一 Stable / rollback = v10.29-r1**。目前没有更新的 Current Test。Stable promotion publisher #48631111429 / run #159 SUCCESS；tag 和 product source 均未移动，产品未重新构建。Exact-source START **2007/2007 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS。r8 是保持行为不变的 Issue #290 步骤；UI、DB/schema、plan/fact、计算/报告、storage/backup、正式表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

Taxo 将模拟行车记录仪纸盘扫描件作为独立来源域处理。

流程：选择驾驶员/车辆/日期 → 添加或打开扫描件 → 自动识别仅作为候选 → 人工检查/编辑区间 → 确认 → 用于报表/统计。

扫描件以稳定记录 ID 保存；统一文档目录只读显示，并可跳转到准确的行车记录仪记录。

自动识别本身不是已确认事实。在用于工作时间分析前，必须由负责人员核对。行车记录仪数据库和扫描文件按照现有备份规则纳入备份。


## 数据与界面语言

切换 Taxo 的界面语言只改变按钮、标题、提示和其他屏幕显示。驾驶活动、工作状态、运输配置以及数据库中保存的规范业务值仍保持原有的乌克兰语值，因此不会因为选择简体中文而改写历史记录、计划/实际数据或用户文件。

官方乌克兰语输出表单也不会被静默翻译。需要其他语言的说明或工作界面时，可使用相应界面语言，但归档、恢复、审计和业务判断继续使用既有的规范数据。

## Stable 10.29-r8 — 更新

- Stable/Latest 为 **v10.29-r8**，exact product source 为 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- GitHub 上的 Stable asset 文件名使用整洁的 `Taxo_v10_29_r8_...` 格式，但已发布的 **portable ZIP** 解压后，顶层文件夹名称中仍包含 `candidate_r8`。这是最终 release-readiness 审核发现的 10.29-r8 已知打包问题；`Taxo.exe` / `Taxo.app` 本身仍报告版本 10.29-r8。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r8 不需要数据迁移。
