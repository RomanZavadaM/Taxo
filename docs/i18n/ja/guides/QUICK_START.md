# クイックスタート — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-10:** **Stable/Latest = v10.29-r8**、不変の正確なソースは `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、クリーンな Stable アセットは 8 個、prerelease=false、GitHub Latest です。**以前の Stable / rollback = v10.29-r1**。現在、より新しい Current Test はありません。Stable promotion publisher #48631111429 / run #159 SUCCESS。tag と product source は移動せず、再ビルドもしていません。Exact-source START **2007/2007 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS。r8 は動作を変えない Issue #290 のステップで、UI、DB/schema、plan/fact、計算/レポート、storage/backup、公式帳票、ユーザーデータは変更していません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->


Windows は Setup/Portable、Windows 7 SP1 x64 は専用 Windows7_x64、macOS は arm64/x86_64 を提供します。START.bat は主にソース試験用です。ZIP 内から直接実行せず、全体を展開してください。

初回起動で `TaxoData` など別ワークスペースを選びます。DB、文書、スキャン、バックアップ、Output、ログが保存されます。

会社 → 従業員/運転者 → 車両 → ルート → 文書番号 → 計画 → 労働時間の順に設定します。実運用、大量変更、更新前にバックアップしてください。

Stable 10.29-r8 はウクライナ語、英語、ドイツ語、スペイン語、フランス語、韓国語、日本語、簡体字中国語をサポートします。メニューの **言語** から選択し、保存後の再起動で適用します。ローカライズは表示のみを変更し、業務データや公式ウクライナ語出力様式を書き換えません。

SMB/NAS はワークスペースロックに従います。OneDrive/Dropbox/Google Drive は一台目の Taxo を閉じ、同期完了後に二台目で開きます。

更新後、起動、ワークスペース、役割、勤務一日、車両文書、文書カタログ、バックアップ/復元を確認します。

## Stable 10.29-r8 — 更新

- Stable/Latest は **v10.29-r8**、exact product source は `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- GitHub 上の Stable asset のファイル名はクリーンな `Taxo_v10_29_r8_...` 形式ですが、公開済みの **portable ZIP** を展開すると、最上位フォルダー名にはまだ `candidate_r8` が含まれます。これは最終 release-readiness 監査で確認された 10.29-r8 の既知のパッケージング問題です。`Taxo.exe` / `Taxo.app` 自体のバージョンは引き続き 10.29-r8 です。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r8 ではデータ移行は不要です。
