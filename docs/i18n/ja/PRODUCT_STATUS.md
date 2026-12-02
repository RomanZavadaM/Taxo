# Taxo 製品状態

**Stable / Latest:** 10.27-r1。**Current Test:** 10.27-r3、正確な product source `4a13bae3ef4790f01ae65e8da0717d7ea014aac7`、canonical assets 8 個、prerelease=true、publisher #46969384618 成功。Issue #769 の製品範囲は統合済みで、recovery のクローズ作業中です。

Taxo は人員/運転者、労働時間の計画/実績、ルート/運行票、命令、文書通信、安全教育/実習、車両/文書、STOIR、アナログタコグラフ、レポート、文書保存、バックアップ/復元を含みます。

統合文書カタログは各モジュール所有のファイルを第二の物理 DB を作らず表示します。OCR/AI は ANALYZE → PROPOSE → REVIEW → 明示的 APPLY のみで、自動 APPLY、黙示的マージ、物理再配置は行いません。

TCC 車両割当は many-to-many で、運用上の運転者↔車両割当とは別です。

## 10.27-r3
- 正確な release: `v10.27-r3`、START 1875/1875 + Windows/Win7/macOS + Defender/integrity PASS
- 所有者の明示承認までは Stable 10.27-r1 を維持
- UI: uk/en/de/es/fr/ko/ja/zh-CN
- 再起動後に適用される保存済み言語選択
- 保存される選択肢の display↔canonical マッピング
- Windows/Windows 7 インストーラー 8 言語
- 全プロジェクト言語の現行ドキュメント
- 明示的承認までは Stable 10.27-r1 を維持
