# Taxo 系统概览

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** **Stable/Latest = v10.29-r1**，exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，保持相同的 8 个 canonical assets。START **1949/1949 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS。Test publisher #47823128673 与 Stable promotion publisher #47826029577 均 SUCCESS；promotion 未 rebuild、未移动 tag，并复用同一 tag/source/assets。Previous Stable / rollback 为 **v10.28-r3**。r1 恢复顶层直接入口 **工时表 / 排班 / 报表**，同时保留 **员工 → 登记 / 计划 / 工时表 / 报表**作为附加路径。DB/schema、plan/fact、storage/backup 和官方表单均未改变。Issues #164/#556 继续 OPEN，用于更广泛的人工 UX 验收。

> **Stable assets：** release maintenance 后，已发布的 10.29-r1 文件使用不含 `candidate` 的清晰名称；version/tag/exact product source 不变，7 个 ZIP/EXE asset 未重新构建并保留 ID/SHA-256，仅 checksum manifest 按新文件名更新。
<!-- TAXO_RELEASE_STATE_END -->

## Historical Current Test 10.28-r8 — 小 viewport 下的车辆文档报表

在 **“车辆文档状态”** 窗口中，日期、两个筛选器、摘要和操作现在分别占用独立行，因此在 deterministic Tk 900×540 stress viewport 中已确认的控件仍可访问。报表数据、文档到期规则、PDF/XLSX 内容、文件名 helper 和 storage 均未改变；#556 继续保持开放，用于实体 DPI 和更广泛的手动 UI 验收。


## Historical Current Test 10.28-r6 — 统一报表保存流程

对于 P-5、**车辆文档状态**和工时报表，先选择 **PDF — 用于打印** 或 **Excel — 用于编辑**，然后只使用一个 **保存…** 操作。P-5 的 **打开上一个** 会打开当前所选格式的最近文件。Control №340 的保存对话框用语也已统一。报表内容和计算均未改变。

Taxo 是面向运输企业的桌面信息系统，将人员、车辆、排班、工作时间、路单、命令、往来函件、培训、文档、维护维修、行车记录仪、报表和备份放在同一工作空间中。

## 主要模块
1. **人员** — 员工卡片、带日期范围的角色、员工文档、有效期控制、排班、考勤和报表。
2. **驾驶员与工作时间** — 计划/实际、分段班次、驾驶/工作/休息、60 天登记和活动证明。
3. **车辆** — 车辆卡片、里程、文档、托管副本、本地文档控制和 TCC 分配。
4. **运营** — 路线、路单、明确的驾驶员–车辆配对、命令和参与人员。
5. **文档** — 企业模板、准备好的 DOCX/PDF、版本、纸质签名、可选扫描件、逻辑文件夹以及保持来源所有权的统一只读目录。
6. **往来函件** — 收文/发文、编号、附件、实际发送/接收、期限、案卷和关联链。
7. **培训与实习** — 标准课程、计划、人员名单、准备文档和独立的完成证据。
8. **STOIR** — 维护/维修事实、维修申请及托管文件。
9. **行车记录仪** — 模拟纸盘、识别候选、人工确认和报表。
10. **备份** — 轻量备份以及完整工作空间迁移/恢复。

## 存储
程序文件与工作数据分离。工作空间包含 SQLite 数据库、托管文档副本、扫描件、Output、备份、归档和日志。

## 本地化
10.27-r3 增加 uk/en/de/es/fr/ko/ja/zh-CN 的仅显示本地化。数据库中业务值仍以乌克兰语作为规范值。乌克兰语官方输出表单不会被静默自动翻译。

## 安全边界
自动建议和识别结果必须由人员确认。国家登记数据、本地运营数据和已保存文件副本保持独立来源与所有权。

## Stable 10.28-r3 — 架构边界
route schedule/time helpers 现在归属 `src/taxo/route_schedule.py`；历史 `main.<name>` 访问通过 import/re-export 保留。r1/r2 的 prepared DOCX/PDF 建议文件名更易读且不再暴露内部 ID。DB/schema、plan/fact、workspace/storage、用户数据和官方乌克兰语输出表单均不改变。


## Historical Test 10.28-r4 — 架构边界
Duration-value 转换 helper 现在属于 `src/taxo/duration_values.py`；旧的 `main.<name>` 访问保留。`main.py` 为 15,414 行。UI/业务行为以及数据/存储契约不变。
