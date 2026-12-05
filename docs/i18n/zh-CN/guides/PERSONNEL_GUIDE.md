# 人员管理

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-05：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r7**，exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`，共 8 个 assets；START 1929/1929、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47552575001 SUCCESS。r7 使 **“分区”** 菜单与人员 navigation 保持一致：普通 navigation 仅保留 **“员工”** → 登记这一条 canonical route；重复的 **“工时表”** 和 **“驾驶员排班”** section entry 仅从该菜单移除，legacy/core/service route 和实际功能仍可通过员工/compatibility route 使用。DB/schema、plan/fact、计算、storage/backup、报表内容、文件名 helper 和官方表单均未改变。
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 的人员导航

使用唯一的顶层 **员工** 入口。在其中可切换 **登记 / 计划 / 工时表 / 报表**。现有驾驶员排班仍可通过 **员工 → 计划** 打开。为兼容性保留内部 legacy/core/service route；员工数据、plan/fact 规则和计算均未改变。


## Current Test 10.28-r6 的 P-5

在 人员 → 报表 中选择 **PDF — 用于打印** 或 **Excel — 用于编辑**，然后使用一个 **保存…**。**打开上一个** 按所选格式工作。P-5 数据、plan/fact 替代规则和报表内容均未改变。

员工只录入一次。基础任职数据与特殊角色分离，角色带日期范围以保留历史。

支持的官方 XLSX 会自动识别，并在应用前显示预览。可以只对比、补全空字段或接受无冲突变更。外部空值永远不会自动删除本地数据。

员工文档的**必需**和**控制有效期**是两个独立设置。托管副本保存在 `Data/EmployeeDocuments`；归档旧文档不会取消该文档类型的要求。

月度排班支持周一至周五、2/2、3/3、每天和指定星期。详细排班支持角色、精确时间、D+、工作地点和自定义周期。实际/缺勤不会被静默覆盖。驾驶员路线计划仍为独立专用计划。

工时制度定义规范工时，不应假定所有岗位每天都是 8 小时。缺勤优先于当天计划，但不删除历史计划。

P-5 和工时余额明确区分计划与实际；只有计划而无实际时，由用户明确决定报表是否采用计划。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 相比 v10.27-r4，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
