# Taxo 产品状态

**Stable / Latest：** 10.27-r4，精确产品源码 `10ee33ff66d8f79757ab40291ea7f709951421bb`，8 个未改变的规范发布文件，`prerelease=false`，GitHub Latest。START 1876/1876、Windows/Win7/macOS、Defender/完整性检查 PASS；promotion publisher #47096686322 成功。**Current Test：** 没有单独的更新 prerelease。上一 Stable / rollback：v10.27-r1。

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
