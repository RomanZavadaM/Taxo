# Taxo 管理指南

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** Stable/Latest 为 **v10.28-r3**。Current Test 为 **v10.28-r10**，exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`，共 8 个 assets；START 1944/1944、Windows/Windows 7/macOS Intel+ARM、Defender/integrity 均 PASS，publisher #47789161383 SUCCESS。r10 是 Issue #290 的有限架构拆分：将 `_merge_dt_intervals` 和 `_subtract_dt_intervals` 从 `main.py` 移到 `src/taxo/datetime_intervals.py`；`main.py` 从 15,172 行降至 15,141 行。UI、DB/schema、plan/fact、attestation 规则、storage/backup、官方表单和用户行为均未改变。Issue #290 仍保持 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

工作空间包含所有可变数据，并与程序文件分离。可以使用本地、SMB/NAS 或同步文件夹，但根据工作空间锁同一时间只能由一个 Taxo 实例占用。

云同步文件夹不要在两台电脑上同时工作。

使用定期轻量备份和周期性完整副本。升级、大批量登记导入或批量修改前必须备份。恢复时要验证数据库和托管文件的实际字节，而不仅是路径。

更新程序不会替换工作空间。更新后检查启动、工作空间、人员、车辆文档、考勤、文档目录和备份。

10.27-r3 将 UI locale 保存为设置；切换语言不会迁移或翻译数据库。

只使用官方 GitHub Release，并核对 SHA-256。Windows/Win7 包在发布前经过恶意软件与完整性检查。新依赖必须符合许可证政策；禁止 PyMuPDF/fitz。

## Stable 10.28-r3 — 更新

- Stable / Latest 为 **v10.28-r3**，exact product source 为 `18a3109524e5ca935d05e89f65baf6f9171d1747`，共有 8 个已验证 assets。
- 相比 v10.27-r4，r1/r2 让已准备 DOCX/PDF 的建议文件名更易读并移除内部 ID；r3 仅做架构调整，将 route schedule/time helpers 移到 `src/taxo/route_schedule.py`。
- r3 不改变 UI/业务行为、DB/schema、plan/fact、workspace/storage、用户数据或官方乌克兰语输出表单。
- workspace 数据始终位于 release 之外。升级前请备份；本版本无需数据迁移。
