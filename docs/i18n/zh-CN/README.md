# Taxo 文档 — 简体中文

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** **Stable/Latest = v10.29-r1**，exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，保持相同的 8 个 canonical assets。START **1949/1949 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS。Test publisher #47823128673 与 Stable promotion publisher #47826029577 均 SUCCESS；promotion 未 rebuild、未移动 tag，并复用同一 tag/source/assets。Previous Stable / rollback 为 **v10.28-r3**。r1 恢复顶层直接入口 **工时表 / 排班 / 报表**，同时保留 **员工 → 登记 / 计划 / 工时表 / 报表**作为附加路径。DB/schema、plan/fact、storage/backup 和官方表单均未改变。Issues #164/#556 继续 OPEN，用于更广泛的人工 UX 验收。
<!-- TAXO_RELEASE_STATE_END -->

此目录包含 Taxo 当前的简体中文文档。业务数据的规范语言仍为乌克兰语；本地化只改变显示文本。

- r5 是 Issue #164 的 UX 调整：P-5、车辆文档状态和工时报表使用格式选择 + 一个保存操作，并统一 Control №340 用语。
- r4 是 Issue #290 的纯架构调整：duration-value helper 移到 `src/taxo/duration_values.py`；`main.py` 15,473 → 15,414 行；行为和数据契约不变。
- r3 是 Issue #290 的纯架构调整：route schedule/time helpers 移至 `src/taxo/route_schedule.py`；`main.py` 15,580 → 15,473 行；行为、DB/schema 和 storage 均未改变。

## 当前版本状态
- **Stable / Latest：** 10.28-r3，exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`，8 个未变更 assets，prerelease=false，GitHub Latest；promotion #47406626938 SUCCESS。
- **Current Test：** v10.28-r8，exact source `1c033aaacb8f725de4b4c70b57b6499303db5765`，8 assets，prerelease=true；START 1931/1931 + platform/security PASS；publisher #47681414488 SUCCESS。
- r1 从已准备 DOCX 的建议文件名中移除内部 snapshot ID，并使用可读时间 + 编辑 revision。
- Issue #164 继续用于更广泛的 UX/文件名工作；Issue #556 继续用于手动 DPI/导航验收。
- 上一 Test：10.28-r2。
## 使用指南
- [快速开始](guides/QUICK_START.md)
- [用户手册](guides/USER_MANUAL.md)
- [管理与备份](guides/ADMIN_GUIDE.md)
- [人员管理](guides/PERSONNEL_GUIDE.md)
- [报表与打印](guides/REPORTS_GUIDE.md)
- [运营与 STOIR](guides/OPERATIONS_STOIR_GUIDE.md)
- [行车记录仪](guides/TACHOGRAPH_GUIDE.md)
- [故障排除](guides/TROUBLESHOOTING.md)

## 系统
- [系统概览](SYSTEM_OVERVIEW.md)
- [数据模型与存储](DATA_MODEL_AND_STORAGE.md)
- [文档存储与 AI 分类](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [产品状态](PRODUCT_STATUS.md)
- [法律与版权](LEGAL_AND_COPYRIGHT.md)

历史 WORKLOG、发布说明和审计记录仍保留在规范项目历史中，不进行追溯性重写。
