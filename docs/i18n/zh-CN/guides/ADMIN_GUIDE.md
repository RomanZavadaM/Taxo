# Taxo 管理指南

<!-- TAXO_RELEASE_STATE_START -->
> **版本状态 — 2026-12-07：** **Stable/Latest = v10.29-r1**，exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`，保持相同的 8 个 canonical assets。START **1949/1949 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/integrity PASS。Test publisher #47823128673 与 Stable promotion publisher #47826029577 均 SUCCESS；promotion 未 rebuild、未移动 tag，并复用同一 tag/source/assets。Previous Stable / rollback 为 **v10.28-r3**。r1 恢复顶层直接入口 **工时表 / 排班 / 报表**，同时保留 **员工 → 登记 / 计划 / 工时表 / 报表**作为附加路径。DB/schema、plan/fact、storage/backup 和官方表单均未改变。Issues #164/#556 继续 OPEN，用于更广泛的人工 UX 验收。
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
