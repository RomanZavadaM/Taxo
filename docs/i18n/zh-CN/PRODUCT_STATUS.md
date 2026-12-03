# Taxo 产品状态

**Stable / Latest：** 10.27-r1。**Current Test：** 10.27-r4，精确产品源码 `10ee33ff66d8f79757ab40291ea7f709951421bb`，8 个规范发布文件，`prerelease=true`；publisher #47074674630 成功。Issue #553 的 r4 保护已集成，仍需所有者手动验收。

Taxo 当前包含人员/驾驶员、工作时间计划/实际、路线/路单、命令、往来函件、培训/实习、车辆与文档、STOIR、模拟行车记录仪、报表、文档存储和备份/恢复。

统一文档目录显示各业务模块自己拥有的文件，不建立第二套物理文档数据库。OCR/AI 采用 ANALYZE → PROPOSE → REVIEW → 明确 APPLY；没有自动 APPLY、静默合并或物理重排。

TCC 车辆分配为 many-to-many，并与运营驾驶员↔车辆分配严格分离。

## 10.27-r4 — 参与人员编辑保护
- 保存角色/备注前再次检查当前活动命令；
- 登记表切换后，旧编辑窗口不能写入之前的命令；
- 保留现有添加/搜索/编辑/删除/重新打开/preview/DOCX/PDF/JPG/backup→restore 覆盖；
- 不改变 DB/schema、计划/实际、存储或冻结的参与人员 snapshot；
- Stable 仍为 10.27-r1。

## 10.27-r3
- 精确发布：`v10.27-r3`，START 1875/1875 + Windows/Win7/macOS + Defender/完整性检查 PASS；
- 未经所有者明确批准，Stable 仍保持 10.27-r1。
- UI：uk/en/de/es/fr/ko/ja/zh-CN；
- 语言选择会保存，并在重新启动后应用；
- 对需要保存的选择项使用 display↔canonical 映射；
- Windows / Windows 7 安装程序支持同样 8 种语言；
- 当前用户、管理员和系统文档提供所有项目语言；
- 在所有者明确批准前 Stable 仍为 10.27-r1。
