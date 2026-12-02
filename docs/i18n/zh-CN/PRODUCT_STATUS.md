# Taxo 产品状态

**Stable / Latest：** 10.27-r1。**Current Test：** 10.27-r3，精确产品源码 `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`，8 个规范发布文件，`prerelease=true`；publisher #46969384618 成功。Issue #769 的产品范围已集成，正在完成 recovery 收尾。

Taxo 当前包含人员/驾驶员、工作时间计划/实际、路线/路单、命令、往来函件、培训/实习、车辆与文档、STOIR、模拟行车记录仪、报表、文档存储和备份/恢复。

统一文档目录显示各业务模块自己拥有的文件，不建立第二套物理文档数据库。OCR/AI 采用 ANALYZE → PROPOSE → REVIEW → 明确 APPLY；没有自动 APPLY、静默合并或物理重排。

TCC 车辆分配为 many-to-many，并与运营驾驶员↔车辆分配严格分离。

## 10.27-r3
- 精确发布：`v10.27-r3`，START 1875/1875 + Windows/Win7/macOS + Defender/完整性检查 PASS；
- 未经所有者明确批准，Stable 仍保持 10.27-r1。
- UI：uk/en/de/es/fr/ko/ja/zh-CN；
- 语言选择会保存，并在重新启动后应用；
- 对需要保存的选择项使用 display↔canonical 映射；
- Windows / Windows 7 安装程序支持同样 8 种语言；
- 当前用户、管理员和系统文档提供所有项目语言；
- 在所有者明确批准前 Stable 仍为 10.27-r1。
