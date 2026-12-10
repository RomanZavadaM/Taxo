# Taxo 管理ガイド

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-10:** **Stable/Latest = v10.29-r8**、不変の正確なソースは `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、クリーンな Stable アセットは 8 個、prerelease=false、GitHub Latest です。**以前の Stable / rollback = v10.29-r1**。現在、より新しい Current Test はありません。Stable promotion publisher #48631111429 / run #159 SUCCESS。tag と product source は移動せず、再ビルドもしていません。Exact-source START **2007/2007 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS。r8 は動作を変えない Issue #290 のステップで、UI、DB/schema、plan/fact、計算/レポート、storage/backup、公式帳票、ユーザーデータは変更していません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

ワークスペースにはすべての変更可能データがあり、プログラムファイルと分離します。ローカル、SMB/NAS、同期フォルダーを利用できますが、ロック規則に従い同時に一つの Taxo だけが所有します。

クラウド同期フォルダーを二台で同時使用しないでください。

定期的な軽量バックアップと周期的な完全コピーを使用します。更新、大量インポート、大量修正前にバックアップします。復元はパスだけでなく DB と管理ファイルの実体を検証します。

プログラム更新でワークスペースを置き換えません。更新後は起動、ワークスペース、人員、車両文書、勤務時間、カタログ、バックアップを確認します。

10.27-r3 は UI locale を設定として保存し、言語変更で DB を移行/翻訳しません。

公式 GitHub リリースのみ使用し SHA-256 を確認します。Windows/Win7 はマルウェア/整合性検査を通ります。新依存関係はライセンスポリシーに従い、PyMuPDF/fitz は禁止です。

## Stable 10.29-r8 — 更新

- Stable/Latest は **v10.29-r8**、exact product source は `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- GitHub 上の Stable asset のファイル名はクリーンな `Taxo_v10_29_r8_...` 形式ですが、公開済みの **portable ZIP** を展開すると、最上位フォルダー名にはまだ `candidate_r8` が含まれます。これは最終 release-readiness 監査で確認された 10.29-r8 の既知のパッケージング問題です。`Taxo.exe` / `Taxo.app` 自体のバージョンは引き続き 10.29-r8 です。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r8 ではデータ移行は不要です。
