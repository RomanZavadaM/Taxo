# Taxo / Driver Worktime

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** **Stable/Latest = v10.29-r1**，exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，保持相同的 8 个 canonical assets。START **1949/1949 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS。Test publisher #47823128673 与 Stable promotion publisher #47826029577 均 SUCCESS；promotion 未 rebuild、未移动 tag，并复用同一 tag/source/assets。Previous Stable / rollback 为 **v10.28-r3**。r1 恢复顶层直接入口 **工时表 / 排班 / 报表**，同时保留 **员工 → 登记 / 计划 / 工时表 / 报表**作为附加路径。DB/schema、plan/fact、storage/backup 和官方表单均未改变。Issues #164/#556 继续 OPEN，用于更广泛的人工 UX 验收。
<!-- TAXO_RELEASE_STATE_END -->

🇺🇦 [Українська](../../README.md) · 🇬🇧 [English](README.en.md) · 🇩🇪 [Deutsch](README.de.md) · 🇪🇸 [Español](README.es.md) · 🇫🇷 [Français](README.fr.md) · 🇰🇷 [한국어](README.ko.md) · 🇯🇵 [日本語](README.ja.md) · 🇨🇳 [简体中文](README.zh-CN.md)

Taxo 是面向运输企业的桌面系统：员工与车辆、排班与工作时间、路单、命令、文档、往来函件、安全培训、维护维修、报表、TCC 车辆报表以及备份。

## 当前状态

**Stable / Latest：** [Taxo 10.28-r3](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3)，exact product source `18a3109524e5ca935d05e89f65baf6f9171d1747`，8 个未变更 assets，prerelease=false，GitHub Latest；promotion #47406626938 SUCCESS。

**Current Test：** [Taxo v10.28-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r8)，exact product source `1c033aaacb8f725de4b4c70b57b6499303db5765`，8 个 assets，prerelease=true；START 1931/1931、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47681414488 SUCCESS。Stable/Latest 仍为 v10.28-r3。

**上一 Stable / rollback：** v10.27-r4 保持 immutable。

## 10.28-r6 的变化

10.28-r6 是 Issue #164 的一个有限 UX 步骤。人员模块顶层只保留一个可见的 **员工** 入口，内部可在 **登记 / 计划 / 工时表 / 报表** 之间切换。现有驾驶员排班仍可通过 **员工 → 计划** 使用。为兼容性保留内部 legacy/core/service route。DB/schema、plan/fact、工时计算、storage/backup、报表内容、文件名 helper 和官方表单均未改变。Issue #164 仍保持开放，用于后续简单/高级模式区分和手动 UI 验收。

## 10.28-r3 的变化

10.28-r3 是保持行为不变的 Issue #290 架构拆分。`time_to_minutes`、`parse_hhmm`、`ROUTE_POINT_TYPES`、`parse_route_schedule_text` 和 `route_schedule_to_text` 一并从 `main.py` 移到纯模块 `src/taxo/route_schedule.py`，避免复制时间逻辑。历史的 `main.<name>` 通过 import/re-export 继续可用。`main.py` 从 15,580 行减少到 15,473 行。UI/业务行为、DB/schema、plan/fact、storage/backup、用户数据以及官方乌克兰语输出表单均未改变。

## 10.28-r2 的变化

导出已准备 DOCX 时，建议文件名不再显示内部 `snapshot_id` 的最后 8 个字符。新格式：`<标题>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`；旧的或无效时间使用 `дата-невідома`。两个导出界面都使用已验证 snapshot 的 `created_at` 和 `edit_revision`。Snapshot/provenance、store/index/catalog、DB/schema 与 DOCX 内容均不改变。
## 10.27-r10 的变化

在 **文档 → 创建可编辑 DOCX 副本** 中，Taxo 不再建议 `_edit` 或 `Taxo_document_edit.docx`。已知源文件时使用 `<原名称>_копія-для-редагування.docx`；否则使用 `Підготовлений_документ_копія-для-редагування.docx`。DOCX 内容、snapshot、目录/存储、数据库/模式以及计划/实际均不改变。

## 10.27-r9 的变化

在 **人员 → 简单工作计划** 中，单个员工姓名为空时，建议的 PDF/XLSX 文件名不再使用技术性的 `ID-...`。如果有人员编号，则使用 `працівник-<人员编号>`；如果姓名和人员编号都为空，则使用 `працівник-<Taxo-ID>`。有姓名的员工和多员工文件名规则保持不变。计划数据、PDF/XLSX 内容、数据库/模式、计划/实际、存储/备份以及乌克兰语官方输出表单均不改变。

## 10.27-r8 变化

在 **Control №340 / 单个驾驶员余额** 中，建议的 PDF 文件名现在与功能名称和统一 UX 规则一致：`Контроль_340_YYYY-MM_<姓名>.pdf`，替代旧的 `Аналіз_340_<姓名>_YYYY_MM.pdf`。计算、PDF 内容、驾驶员/月选择、DB/schema、plan/fact、storage/backup 以及官方乌克兰语输出表单均未改变。Issue #164 仍保持 OPEN，用于更广泛的 UX/报告命名工作。

## 10.27-r7 变化

在 **车辆文档 → 状态报表** 中，建议的 PDF/XLSX 文件名现在包含状态日期、车辆范围（在运营/全部车辆）和状态范围（问题/全部状态）。四种筛选组合因此使用不同且可读的文件名，减少误覆盖其他选择结果的风险。报表内容/筛选、DB/schema、业务规则、storage/backup 和官方乌克兰语输出表单均不改变。Issue #164 继续保持 OPEN，用于更广泛的 UX/报表命名工作。

## 10.27-r6 变化

在 **命令 → 参与人员 / 车辆** 中，选择提示和编辑窗口中的 identity 会根据容器实际宽度动态换行。Live Tk regression 检查 picker 760×520 与 edit dialog 520×240，并确认主要操作按钮仍可见且可访问。这只是 UI 变化：DB/schema、业务逻辑、storage 和官方乌克兰语输出表单均不改变。Issue #556 继续保持 OPEN，用于更广泛的手动 DPI/导航验收。

## 10.27-r5 变化

在 **人员 → 报表 → P-5 工时表**中，两种人员范围现在使用不同文件名：`Табель_П5_YYYY-MM_активні-працівники.*` 与 `Табель_П5_YYYY-MM_усі-працівники.*`。只改变建议的输出文件名；P-5 内容、计划/实际、数据库、存储和备份逻辑不变。Issue #164 继续用于更广泛的 UX 工作。

## 10.27-r4 变化

r4 加强了 **命令 → 参与人员 / 车辆** 的编辑保护。保存角色或备注前，Taxo 会再次检查当前活动命令。如果编辑窗口仍打开时登记表已切换到另一条命令，旧窗口会拒绝写入、保持原行不变，并提示重新打开编辑。现有 regression 已覆盖添加/搜索/编辑/删除/重新打开/preview/DOCX/PDF/JPG 和 backup→restore。Issue #553 在所有者明确验收并将 r4 提升为 Stable 后已作为 completed 关闭。

## 10.27-r3 本地化

Taxo 10.27-r3 提供 **乌克兰语、英语、德语、西班牙语、法语、韩语、日语和简体中文**界面。

- 语言选择器位于应用程序菜单中；
- 选择会保存在当前工作空间中，并在重新启动 Taxo 后生效；
- 乌克兰语继续作为数据库中业务值的规范语言；
- 翻译仅用于显示，不会改写 SQLite 值、计划/实际数据或用户文件；
- Windows 与 Windows 7 安装程序支持同样的 8 种语言；
- 官方乌克兰语输出表单不会被静默自动翻译。

## r2 的变化

r2 不改变业务行为：`parse_attestation_period` 与 `format_attestation_period` 从 `main.py` 移至 `src/taxo/attestation_period.py`。`main.py` 从 15,597 行减少到 15,579 行。路由解析器没有移动，共用的 `time_to_minutes` 逻辑也没有复制。

## 主要模块

- **人员：** 员工档案、角色、证件与有效期、排班、考勤和报表。
- **驾驶员与工作时间：** 计划/实际、班次片段、工作与休息控制、60 天登记和活动证明。
- **运营：** 路线、路单、明确的驾驶员–车辆配对、命令、参与人员与车辆。
- **文档：** 自有模板、准备好的 DOCX/PDF、版本控制、纸质签字与扫描件、筛选和逻辑文件夹。
- **往来函件：** 收文/发文、编号、附件、状态、期限、案卷/主题和关联链。
- **培训与实习：** 典型课程、计划、员工、准备文档、事件式培训及实际完成记录。
- **车辆与维护维修：** 车辆档案、里程、文档、托管副本、维护/维修和状态控制。
- **行车记录仪：** 模拟纸盘、已核验时间区间和报告。
- **备份：** 轻量备份和完整工作空间迁移。

## 下载 — Stable 10.28-r3

[START ZIP](https://github.com/RomanZavadaM/Taxo/releases/download/v10.28-r3/Taxo_v10_28_candidate_r3_START.zip) · [SHA256](https://github.com/RomanZavadaM/Taxo/releases/download/v10.28-r3/SHA256SUMS_v10_28_r3.txt) · [完整发布页](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.28-r3)

## 数据与文档

数据库、扫描件和个人文档保存在独立工作空间中，不包含在程序发布包里。更新或批量修改前请先建立备份。

[用户文档索引](zh-CN/README.md) · [乌克兰语原始文档](../README.md)

开发/恢复流程从 [START_HERE.md](../../START_HERE.md) 开始；实时 GitHub 状态是分支、PR、CI 和发布状态的最终依据。

Taxo 是 **专有软件**。Copyright © 2026 Roman Zavada (Роман Завада). All rights reserved. [LICENSE](../../LICENSE.md).
