# Taxo 管理ガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-05:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r6**、exact product source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`、8 assets で、START 1924/1924、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47541771131 SUCCESS です。r6 は人事領域の重複した最上位入口を整理し、表示される入口を **「従業員」** 1つにします。内部では **登録 / 計画 / 勤務表 / レポート** を移動でき、運転者スケジュールは 従業員 → 計画 から引き続き開けます。legacy/core/service route は保持されます。DB/schema、plan/fact、計算、storage/backup、レポート内容、ファイル名 helper、公式フォームは変更していません。
<!-- TAXO_RELEASE_STATE_END -->

ワークスペースにはすべての変更可能データがあり、プログラムファイルと分離します。ローカル、SMB/NAS、同期フォルダーを利用できますが、ロック規則に従い同時に一つの Taxo だけが所有します。

クラウド同期フォルダーを二台で同時使用しないでください。

定期的な軽量バックアップと周期的な完全コピーを使用します。更新、大量インポート、大量修正前にバックアップします。復元はパスだけでなく DB と管理ファイルの実体を検証します。

プログラム更新でワークスペースを置き換えません。更新後は起動、ワークスペース、人員、車両文書、勤務時間、カタログ、バックアップを確認します。

10.27-r3 は UI locale を設定として保存し、言語変更で DB を移行/翻訳しません。

公式 GitHub リリースのみ使用し SHA-256 を確認します。Windows/Win7 はマルウェア/整合性検査を通ります。新依存関係はライセンスポリシーに従い、PyMuPDF/fitz は禁止です。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
