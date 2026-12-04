# Taxo 文档 — 简体中文

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-04：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r4**，exact product source `2e08336a507d2599d666b3354870964e8a7f40df`，共 8 个 assets；START 1918/1918、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS。r4 仅为架构调整：duration-value helper 移到 `src/taxo/duration_values.py`；用户行为、DB/schema、plan/fact、storage/backup、用户数据和官方乌克兰语输出均未改变。
<!-- TAXO_RELEASE_STATE_END -->

此目录包含 Taxo 当前的简体中文文档。业务数据的规范语言仍为乌克兰语；本地化只改变显示文本。

- r4 是 Issue #290 的纯架构调整：duration-value helper 移到 `src/taxo/duration_values.py`；`main.py` 15,473 → 15,414 行；行为和数据契约不变。
- r3 是 Issue #290 的纯架构调整：route schedule/time helpers 移至 `src/taxo/route_schedule.py`；`main.py` 15,580 → 15,473 行；行为、DB/schema 和 storage 均未改变。

## 当前版本状态
- **Stable / Latest：** 10.28-r3，exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`，8 个未变更 assets，prerelease=false，GitHub Latest；promotion #47406626938 SUCCESS。
- **Current Test：** v10.28-r4，exact source `2e08336a507d2599d666b3354870964e8a7f40df`，8 个 assets，prerelease=true；Stable/Latest 保持 v10.28-r3。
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
