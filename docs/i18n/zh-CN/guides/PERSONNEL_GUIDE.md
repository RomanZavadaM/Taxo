# 人员管理

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-04：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r4**，exact product source `2e08336a507d2599d666b3354870964e8a7f40df`，共 8 个 assets；START 1918/1918、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS。r4 仅为架构调整：duration-value helper 移到 `src/taxo/duration_values.py`；用户行为、DB/schema、plan/fact、storage/backup、用户数据和官方乌克兰语输出均未改变。
<!-- TAXO_RELEASE_STATE_END -->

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
