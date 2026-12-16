# 文档存储与 AI 分类

<!-- TAXO_RELEASE_STATE_START -->
> **[稳定版 10.29-r9](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r9)** · 2026-12-16 · [上一版本 10.29-r8](https://github.com/RomanZavadaM/Taxo/releases/tag/v10.29-r8)
<!-- TAXO_RELEASE_STATE_END -->

最后保存的报告路径仅在当前窗口打开时保留。重新打开不会将其登记到目录中。请将文件保存到已纳入备份的文件夹。 更新前请备份工作文件夹。数据库结构未变，无需迁移数据。

Taxo 在多个业务模块自有存储之上提供逻辑统一目录，不把所有文件移动到一个物理文件夹或新的数据库中。

当前来源包括：PaperDocuments/DocumentVault、命令、往来函件、员工文档、车辆文档、行车记录仪扫描件、STOIR 事件文档和维修申请文档。使用稳定 Taxo ID 识别具体记录。

**打开所选** 打开经过验证的文件；**转到来源** 打开拥有该文件的模块和准确记录。“我的文件夹”保存逻辑引用，而不是重复文件字节。

托管副本保留必要的来源信息、文件大小和 SHA-256。数据库中有非空路径并不等于文件字节仍然存在。归档不会静默删除托管文件。

允许的 AI/OCR 流程为：ANALYZE → PROPOSE → REVIEW → 用户明确 APPLY。禁止自动 APPLY、静默合并重复项、静默覆盖元数据和自动物理重排。

完整备份/恢复包含所有托管来源文件族，并验证其文件。
