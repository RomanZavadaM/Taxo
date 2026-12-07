# Taxo 用户手册

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** **Stable/Latest = v10.29-r1**，exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，保持相同的 8 个 canonical assets。START **1949/1949 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS。Test publisher #47823128673 与 Stable promotion publisher #47826029577 均 SUCCESS；promotion 未 rebuild、未移动 tag，并复用同一 tag/source/assets。Previous Stable / rollback 为 **v10.28-r3**。r1 恢复顶层直接入口 **工时表 / 排班 / 报表**，同时保留 **员工 → 登记 / 计划 / 工时表 / 报表**作为附加路径。DB/schema、plan/fact、storage/backup 和官方表单均未改变。Issues #164/#556 继续 OPEN，用于更广泛的人工 UX 验收。
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 — 统一报表保存流程

对于 P-5、**车辆文档状态**和工时报表，先选择 **PDF — 用于打印** 或 **Excel — 用于编辑**，然后只使用一个 **保存…** 操作。P-5 的 **打开上一个** 会打开当前所选格式的最近文件。Control №340 的保存对话框用语也已统一。报表内容和计算均未改变。

适用于调度、工时、人事、车辆/路线和行车记录仪审核人员。

## 导航
主要区域：人员、考勤、排班、车辆、路线、文档、行车记录仪、报表和设置。运营区域还包括命令、往来函件、培训、实习和 STOIR。

## 人员
员工只创建一次，角色带有效日期。文档的“必需”和“控制有效期”彼此独立。选择的本地文件会复制到托管工作空间。支持的官方 XLSX 在应用前先预览；外部空字段不会自动清空本地值，身份冲突必须人工确认。

## 计划与实际
计划和实际是不同数据。月度排班、详细班次、工时制度和缺勤不会静默覆盖已确认实际。驾驶员路线排班与一般人员排班保持分离。

## 车辆与 TCC
车辆卡片包含登记、所有/使用形式、里程和文档。可以有多个活动文档；归档必须明确执行。TCC 分配与运营驾驶员分配保持分离。

## 运营
路线保存准确时间场景。路单由计划/路线生成，支持跨日路线、里程和文档警告。命令支持员工、车辆/配对以及 DOCX/PDF/JPG。

## 文档与往来函件
统一目录不复制文件。**打开所选** 打开文件，**转到来源** 打开业务记录。纸质签名和扫描件是两个独立事实。往来函件管理收文/发文、附件、实际收发、状态、期限和案卷。

## 培训/STOIR/行车记录仪
生成培训文档不等于培训已经完成。STOIR 保存事件/申请及真实附件。行车记录仪自动识别在人工确认前只是候选。

## 备份
定期备份；迁移电脑前建立完整工作空间副本，并先在新/测试位置验证恢复。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 相比 v10.27-r4，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
