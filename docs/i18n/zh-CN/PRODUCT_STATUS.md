# Taxo 产品状态

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-06：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r9**，exact product source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`，共 8 个 assets；START 1938/1938、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47690626094 SUCCESS。r9 是 Issue #290 的有限架构拆分：将 12 个工作区段规范化/完整性 pure helper 从 `main.py` 移至 `src/taxo/worklog_segments.py`；`main.py` 从 15,414 行降至 15,172 行。UI、DB/schema、plan/fact、storage/backup、官方表单及用户行为均未改变。Issue #290 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r9 — 工作区段架构
- 12 个 pure 规范化/完整性 helper 从 `main.py` 移至 `src/taxo/worklog_segments.py`。
- 旧的 `main.<name>` / `core.<name>` 访问通过 import/re-export 保持兼容。
- `main.py`：15,414 → 15,172 行。
- UI、DB/schema、plan/fact、storage/backup、用户数据及官方表单均未改变。
- Issue #290 仍为 OPEN。

## 10.28-r5 — 报表 UX 与术语
- P-5：格式选择 + 一个 **保存…** + 一个 **打开上一个**。
- 车辆文档状态：格式选择 + 一个 **保存…**。
- 所选员工及 legacy 工时报表：格式选择 + 一个 **保存…**。
- Control №340 保存用语已统一。
- 内容/计算、DB/schema、plan/fact、storage/backup、文件名 helper 和 navigation route 均未改变。
- Stable/Latest 仍为 v10.28-r3，r5 为 Current Test。

**Stable / Latest：** 10.28-r3，exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`，8 个未变 assets，prerelease=false，GitHub Latest；promotion #47406626938 SUCCESS。**Current Test：** v10.28-r9，exact source `29e46c0f60a63a357e8ba9153fdd2e23cbad92a2`，8 assets，prerelease=true；START 1938/1938 + platform/security PASS；publisher #47690626094 SUCCESS。

## 10.28-r4 — duration-value 架构
- 7 个 duration helper 从 `main.py` 移到 `src/taxo/duration_values.py`。
- 旧的 `main.<name>` 访问通过 import/re-export 保留。
- `main.py`：15,473 → **15,414** 行。
- UI/业务行为、DB/schema、plan/fact、storage/backup、用户数据和官方乌克兰语输出均未改变。
- Stable/Latest 仍为 v10.28-r3；r4 为上一版 Test，r5 为 Current Test。

## 10.28-r3 — 路线时刻架构
- `time_to_minutes`、`parse_hhmm`、`ROUTE_POINT_TYPES`、`parse_route_schedule_text` 和 `route_schedule_to_text` 一并移至 `src/taxo/route_schedule.py`；
- 历史的 `main.<name>` 访问通过 import/re-export 保留；
- `main.py`：15,580 → 15,473 行；no-growth guard 为 15,473；
- 新模块不依赖 Tk，也不 import `main`；
- UI/业务行为、DB/schema、plan/fact、storage/backup、用户数据以及官方乌克兰语输出表单均未改变；
- Issue #290 继续保持 OPEN，用于后续分步模块化。

## 10.28-r2 — prepared PDF 文件名
- 建议文件名不含内部文档 ID 后缀；
- 格式：`<标题>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`；
- 旧/无效时间：`дата-невідома`；
- PDF 内容、provenance、catalog/store/index、DB/schema 和 plan/fact 不变；
- Issue #164 继续保持开放，用于更广泛的文件名 UX 工作。

## 10.28-r2 — 已准备 DOCX 文件名
- 内部 `snapshot_id` 不再显示在建议文件名中；
- 格式：`<标题>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`；
- 旧的/无效时间使用 `дата-невідома`；
- 导出界面使用已验证的 `created_at + edit_revision`；
- snapshot/provenance、store/index/catalog、DB/schema 与 DOCX 内容均不改变；
- Issue #164 继续保持开放。
## 10.27-r10 — 可编辑 DOCX 副本文件名
- 移除用户可见的 `_edit` 与 `Taxo_document_edit.docx`；
- 已知源文件：`<名称>_копія-для-редагування.docx`；
- fallback：`Підготовлений_документ_копія-для-редагування.docx`；
- DOCX 内容、snapshot、目录/存储、数据库/模式以及计划/实际不变；
- Issue #164 继续保持开放。

## 10.27-r9 — 简单月度工作计划文件名回退
- 单个员工姓名为空时，不再建议 `ID-...`。
- 有人员编号：`працівник-<人员编号>`。
- 姓名和人员编号都为空：`працівник-<Taxo-ID>`。
- 有姓名员工、多员工选择、计划数据、PDF/XLSX 内容、数据库/模式、计划/实际、存储/备份均不变。
- Issue #164 继续保持开放，用于更广泛的 UX/报告命名工作。

## 10.27-r8 — Control №340 文件名
- 建议 PDF 文件名：`Контроль_340_YYYY-MM_<姓名>.pdf`；
- 不再建议旧格式 `Аналіз_340_<姓名>_YYYY_MM.pdf`；
- 计算、PDF 内容、驾驶员/月选择、DB/schema、plan/fact、storage/backup 均未改变；
- Issue #164 仍保持 OPEN，用于更广泛的 UX/报告命名工作。

## 10.27-r7 — 车辆文档状态报表文件名
- 文件名包含状态日期、车辆范围和状态范围；
- 在运营/全部车辆 × 问题/全部状态四种组合使用不同且可读的 PDF/XLSX 名称；
- 报表内容/筛选、DB/schema/business/storage/backup 均不改变；
- Issue #164 继续保持 OPEN，用于更广泛的 UX/报表命名工作。

## 10.27-r6 — 窄窗口参与人员界面
- 选择提示和编辑 identity 根据实际容器宽度换行；
- live Tk regression 检查 picker 760×520 和 edit dialog 520×240；
- 主要操作按钮保持可见且位于对话框边界内；
- DB/schema/business/storage 与官方乌克兰语输出表单不变；
- Issue #556 继续保持 OPEN，用于更广泛的手动 DPI/导航验收。

## 10.27-r5 — P-5 文件名范围
- 仅活动员工：`Табель_П5_YYYY-MM_активні-працівники.*`；
- 全部员工：`Табель_П5_YYYY-MM_усі-працівники.*`；
- 只改变建议的文件名；P-5 内容、计划/实际、DB/storage/backup 不变；
- Issue #164 继续用于更广泛的 UX 工作。

## 10.27-r4 — 参与人员编辑保护
- 保存角色/备注前再次检查当前活动命令；
- 登记表切换后，旧编辑窗口不能写入之前的命令；
- 保留现有添加/搜索/编辑/删除/重新打开/preview/DOCX/PDF/JPG/backup→restore 覆盖；
- 不改变 DB/schema、计划/实际、存储或冻结 participant snapshot；
- Issue #553 在所有者明确验收后已作为 completed 关闭。

Taxo 当前包含人员/驾驶员、工作时间计划/实际、路线/路单、命令、往来函件、培训/实习、车辆与文档、STOIR、模拟行车记录仪、报表、文档存储和备份/恢复。

统一文档目录显示各业务模块自己拥有的文件，不建立第二套物理文档数据库。OCR/AI 采用 ANALYZE → PROPOSE → REVIEW → 明确 APPLY。

## 本地化
runtime UI 与 Windows/Windows 7 安装程序支持 uk/en/de/es/fr/ko/ja/zh-CN。本地化仅用于显示，不会静默改写或翻译已保存的 canonical 业务值、自由用户数据或官方乌克兰语输出文档。
