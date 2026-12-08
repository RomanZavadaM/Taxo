# 报表与打印

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-08：** **Stable/Latest = v10.29-r1**，exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，包含 8 个采用干净文件名的 Stable assets。**Current Test = v10.29-r2**，exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`，8 assets，prerelease=true；exact-source START **1961/1961 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS，publisher #48036247867 SUCCESS。r2 是 Issue #290 的有限、保持行为不变的架构步骤：将 `MONTH_NAMES_UA`、`fmt_date`、`month_dates`、`month_name_ua` 从 `main.py` 移至 `src/taxo/calendar_values.py`；`main.py` 从 15,141 行降至 15,120 行。UI、DB/schema、plan/fact、报表、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 继续保持 OPEN。
<!-- TAXO_RELEASE_STATE_END -->


在 **“车辆文档状态”** 窗口中，日期、两个筛选器、摘要和操作现在分别占用独立行，因此在 deterministic Tk 900×540 stress viewport 中已确认的控件仍可访问。报表数据、文档到期规则、PDF/XLSX 内容、文件名 helper 和 storage 均未改变；#556 继续保持开放，用于实体 DPI 和更广泛的手动 UI 验收。


## 10.28-r5 — 统一报表保存流程

对于 P-5、**车辆文档状态**和工时报表，先选择 **PDF — 用于打印** 或 **Excel — 用于编辑**，然后只使用一个 **保存…** 操作。P-5 的 **打开上一个** 会打开当前所选格式的最近文件。Control №340 的保存对话框用语也已统一。报表内容和计算均未改变。

Taxo 可为考勤、排班、人员、驾驶员工作/休息控制、60 天登记、路单、活动证明、车辆文档状态等生成 PDF 和/或 Excel。

系统不会凭空生成缺失的实际数据。PDF 面向打印；Excel 在提供时用于受控编辑/分析。正式使用前应预览。纸质签名和扫描件是独立事实。生成的 Output 不会自动成为统一目录中的来源文档。

员工排班报表必须明确选择人员。车辆文档报表按指定日期计算，本地文档控制与国家登记对账相互独立。

PDF/图片可在内部查看，DOCX 在适当时通过外部程序打开。如果生成文件丢失，应从拥有该文件的业务记录重新生成。


## 数据安全

报表界面的语言切换只影响屏幕显示。数据库中的规范业务值、计划/实际数据以及用户文件不会因为界面语言改变而被翻译或改写。官方乌克兰语输出表单仍按既定格式生成；需要其他语言版本时应单独明确选择相应输出，而不是静默替换原始内容。

## 车辆文档报表文件名 — 10.27-r7
PDF/XLSX 建议文件名现在包含报表日期、车辆范围（运营中/全部车辆）和状态范围（问题与警告/全部状态）。报表内容与筛选逻辑不变；该变化仅用于避免不同筛选组合使用相同建议文件名而发生覆盖。

## Control №340 PDF 文件名 — 10.27-r8
对于 **Control №340 / 单个驾驶员余额**，建议的 PDF 文件名现为 `Контроль_340_YYYY-MM_<姓名>.pdf`，替代旧的 `Аналіз_340_<姓名>_YYYY_MM.pdf`。计算、PDF 内容和报告数据均未改变，仅调整建议文件名。


## 简单月度工作计划文件名回退 — 10.27-r9
对于姓名为空的单个员工，Taxo 不再在 PDF/XLSX 文件名中建议 `ID-...`。有人员编号时使用 `працівник-<人员编号>`，否则使用 `працівник-<Taxo-ID>`。有姓名员工和多员工选择的文件名、数据与文档内容均不改变。

## 可编辑 DOCX 副本文件名 — 10.27-r10
Taxo 建议 `<原名称>_копія-для-редагування.docx`；如果源路径不可用，则使用 `Підготовлений_документ_копія-для-редагування.docx`。文档、snapshot、登记、目录和存储均不改变。

## 路线时刻架构 — 10.28-r3
10.28-r3 不改变报表内容或打印规则。路线点 parser/serializer 与共享时间 helper 一并从 `main.py` 移到 `src/taxo/route_schedule.py`，避免重复 `time_to_minutes`。历史的 `main.<name>` API 保持可用。路单路线值、跨午夜处理、DB/schema、plan/fact、storage 和官方乌克兰语表单均未改变。

## 已准备 DOCX 文件名 — 10.28-r2
建议 DOCX 文件名现在为 `<标题>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`，不再显示内部 snapshot ID。旧的/无效时间使用 `дата-невідома`。Snapshot、provenance、注册、存储和 DOCX 内容均不改变。

## Prepared PDF 文件名 — 10.28-r2
对于受控 prepared-document PDF 副本，Taxo 建议使用 `<标题>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`。旧时间无法读取时使用 `дата-невідома`。内部文档 ID 不再显示，PDF 内容和 provenance 不变。

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
