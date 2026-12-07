# 运营与 STOIR

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r10**，exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`，共 8 个 assets；START 1944/1944、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47789161383 SUCCESS。r10 是 Issue #290 的有限架构拆分：将 `_merge_dt_intervals` 和 `_subtract_dt_intervals` 从 `main.py` 移到 `src/taxo/datetime_intervals.py`；`main.py` 从 15,172 行降至 15,141 行。UI、DB/schema、plan/fact、attestation 规则、storage/backup、官方表单和用户行为均未改变。Issue #290 仍保持 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

运营工作区包括路线、驾驶员–车辆配对、路单、命令和准备文档。

命令可以包含多名员工/多辆车辆和明确配对，参与人员可编辑。企业流程规定纸质签字为准时，纸质原件仍是主要依据。

路单是由计划/路线数据生成的输出文档，支持日期导航、跨日路线、计划/实际里程、人员/车辆分配和文档警告。

STOIR 保存维护/维修事实以及独立维修申请。附加到事件/申请的真实文件会复制到 `Data/STOIRDocuments`，并与准确车辆和业务记录关联。原始用户文件不会被移动/删除；系统检查大小、哈希和工作空间路径边界。完整备份包含文件及元数据。


## 数据与语言边界

界面语言只改变屏幕上的说明、按钮和标题。维修事件、申请状态、车辆资料、里程数据以及附加文件仍使用原有的规范业务值和存储规则；切换语言不会改写数据库、用户文件或历史记录。需要打印或归档的官方乌克兰语材料也不会被静默翻译。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 相比 v10.27-r4，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
