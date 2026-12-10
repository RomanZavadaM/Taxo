# Taxo 管理指南

<!-- TAXO_RELEASE_STATE_START -->
> **发布状态 — 2026-12-10：** **Stable/Latest = v10.29-r8**，不可变精确源 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`，8 个名称整洁的 Stable 资产，prerelease=false，GitHub Latest。**上一 Stable / rollback = v10.29-r1**。目前没有更新的 Current Test。Stable promotion publisher #48631111429 / run #159 SUCCESS；tag 和 product source 均未移动，产品未重新构建。Exact-source START **2007/2007 PASS**，Windows/Windows 7/macOS Intel+ARM SUCCESS，Defender/完整性 PASS。r8 是保持行为不变的 Issue #290 步骤；UI、DB/schema、plan/fact、计算/报告、storage/backup、正式表单和用户数据均未改变。Issues #164/#290/#556 仍为 OPEN。
<!-- TAXO_RELEASE_STATE_END -->

工作空间包含所有可变数据，并与程序文件分离。可以使用本地、SMB/NAS 或同步文件夹，但根据工作空间锁同一时间只能由一个 Taxo 实例占用。

云同步文件夹不要在两台电脑上同时工作。

使用定期轻量备份和周期性完整副本。升级、大批量登记导入或批量修改前必须备份。恢复时要验证数据库和托管文件的实际字节，而不仅是路径。

更新程序不会替换工作空间。更新后检查启动、工作空间、人员、车辆文档、考勤、文档目录和备份。

10.27-r3 将 UI locale 保存为设置；切换语言不会迁移或翻译数据库。

只使用官方 GitHub Release，并核对 SHA-256。Windows/Win7 包在发布前经过恶意软件与完整性检查。新依赖必须符合许可证政策；禁止 PyMuPDF/fitz。

## Stable 10.29-r8 — 更新

- Stable/Latest 为 **v10.29-r8**，exact product source 为 `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`，共有 8 个 canonical assets。
- 已恢复顶层直接入口 **工时表 / 排班 / 报表**；**员工 → 登记 / 计划 / 工时表 / 报表**继续作为附加路径保留。
- GitHub 上的 Stable asset 文件名使用整洁的 `Taxo_v10_29_r8_...` 格式，但已发布的 **portable ZIP** 解压后，顶层文件夹名称中仍包含 `candidate_r8`。这是最终 release-readiness 审核发现的 10.29-r8 已知打包问题；`Taxo.exe` / `Taxo.app` 本身仍报告版本 10.29-r8。
- Workspace 数据不包含在 release 中。更新前请创建 backup；10.29-r8 不需要数据迁移。
