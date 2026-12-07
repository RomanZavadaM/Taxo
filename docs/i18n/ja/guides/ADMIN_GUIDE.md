# Taxo 管理ガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

ワークスペースにはすべての変更可能データがあり、プログラムファイルと分離します。ローカル、SMB/NAS、同期フォルダーを利用できますが、ロック規則に従い同時に一つの Taxo だけが所有します。

クラウド同期フォルダーを二台で同時使用しないでください。

定期的な軽量バックアップと周期的な完全コピーを使用します。更新、大量インポート、大量修正前にバックアップします。復元はパスだけでなく DB と管理ファイルの実体を検証します。

プログラム更新でワークスペースを置き換えません。更新後は起動、ワークスペース、人員、車両文書、勤務時間、カタログ、バックアップを確認します。

10.27-r3 は UI locale を設定として保存し、言語変更で DB を移行/翻訳しません。

公式 GitHub リリースのみ使用し SHA-256 を確認します。Windows/Win7 はマルウェア/整合性検査を通ります。新依存関係はライセンスポリシーに従い、PyMuPDF/fitz は禁止です。

## Stable 10.29-r1 — 更新

- Stable/Latest は **v10.29-r1**、exact product source は `f91b204013de3eed8ce475dd88cfb422e39dffdf`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- 公開済み Stable パッケージは内部用 `candidate` 表記のない `Taxo_v10_29_r1_...` 名を使用します。7 個の ZIP/EXE/START asset は再ビルドせず同じ asset ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r1 ではデータ移行は不要です。
