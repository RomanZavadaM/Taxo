# Taxo 产品状态

**Stable / Latest：** 10.27-r1。**Current Test：** 10.27-r2。**开发中候选：** 10.27-r3 本地化（Issue #769）。

Taxo 当前包含人员/驾驶员、工作时间计划/实际、路线/路单、命令、往来函件、培训/实习、车辆与文档、STOIR、模拟行车记录仪、报表、文档存储和备份/恢复。

统一文档目录显示各业务模块自己拥有的文件，不建立第二套物理文档数据库。OCR/AI 采用 ANALYZE → PROPOSE → REVIEW → 明确 APPLY；没有自动 APPLY、静默合并或物理重排。

TCC 车辆分配为 many-to-many，并与运营驾驶员↔车辆分配严格分离。

## 10.27-r3
- UI：uk/en/de/es/fr/ko/ja/zh-CN；
- 语言选择会保存，并在重新启动后应用；
- 对需要保存的选择项使用 display↔canonical 映射；
- Windows / Windows 7 安装程序支持同样 8 种语言；
- 当前用户、管理员和系统文档提供所有项目语言；
- 在所有者明确批准前 Stable 仍为 10.27-r1。
