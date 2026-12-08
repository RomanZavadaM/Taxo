# Taxo 用户手册

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-08：** **Stable/Latest = v10.29-r1**，exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，包含 8 个采用干净文件名的 Stable assets。**Current Test = v10.29-r2**，exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`，8 assets，prerelease=true；exact-source START **1961/1961 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS，publisher #48036247867 SUCCESS。r2 是 Issue #290 的有限、保持行为不变的架构步骤：将 `MONTH_NAMES_UA`、`fmt_date`、`month_dates`、`month_name_ua` 从 `main.py` 移至 `src/taxo/calendar_values.py`；`main.py` 从 15,141 行降至 15,120 行。UI、DB/schema、plan/fact、报表、storage/backup、官方表单和用户数据均未改变。Issues #164/#290/#556 继续保持 OPEN。
<!-- TAXO_RELEASE_STATE_END -->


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

## Stable 10.29-r1 — 更新

- Stable/Latest 为 **v10.29-r1**，exact product source 为 `f91b204013de3eed8ce475dd88cfb422e39dffdf`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- 已发布的 Stable 软件包使用不含内部 `candidate` 标记的 `Taxo_v10_29_r1_...` 清晰名称。7 个 ZIP/EXE/START asset 未重新构建并保留相同 asset ID/SHA-256；仅 checksum manifest 按新文件名更新。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r1 不需要数据迁移。
