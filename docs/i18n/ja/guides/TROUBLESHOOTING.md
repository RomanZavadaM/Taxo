# トラブルシューティング

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-10:** **Stable/Latest = v10.29-r8**、不変の正確なソースは `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、クリーンな Stable アセットは 8 個、prerelease=false、GitHub Latest です。**以前の Stable / rollback = v10.29-r1**。現在、より新しい Current Test はありません。Stable promotion publisher #48631111429 / run #159 SUCCESS。tag と product source は移動せず、再ビルドもしていません。Exact-source START **2007/2007 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS。r8 は動作を変えない Issue #290 のステップで、UI、DB/schema、plan/fact、計算/レポート、storage/backup、公式帳票、ユーザーデータは変更していません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

**起動しない:** 完全パッケージを展開/インストールし、START.bat を ZIP 内から実行しません。

**ワークスペースを開けない:** パス、書込権限、ロックを確認します。同期フォルダーは同期完了を待ち、並行使用を避けます。

**文書コピーがない:** DB のパスだけでは実体を保証しません。管理ストレージと完全バックアップを確認し、原本/バックアップがなければ元ファイルを再構成できません。

**レポートに実績がない:** 計画と実績は別です。実績を入力/確認するか、明示的に計画利用を許可します。

**言語が変わらない:** 10.27-r3 は再起動後に保存言語を適用します。

**インストーラー言語が違う:** 再起動し 8 言語から選択します。アプリ言語は Taxo 内で別に選びます。

更新後、起動、ワークスペース、役割、車両文書、勤務一日、カタログ、バックアップ/復元を確認します。

## Windows Defender / SmartScreen

実行用ビルドは公式 Stable release からのみ取得し、`SHA256SUMS_v10_29_r8.txt` と SHA-256 を照合してください。Defender や SmartScreen を全体で無効にしないでください。Windows がファイルをブロックまたは隔離した場合は、まず checksum を確認し、**Windows セキュリティ → 保護の履歴**を確認します。SmartScreen の警告を回避するのは公式 release の検証済みファイルに限り、SHA-256 が一致しない場合は実行しないでください。

## macOS がアプリをブロックする場合

ZIP を完全に展開します。Gatekeeper が `Taxo.app` をブロックした場合は、公式 Stable release 由来で checksum が一致することを確認し、**Control-click → Open** または **System Settings → Privacy & Security → Open Anyway** を使用します。macOS の保護を全体で無効にしないでください。

## Portable フォルダーを移動した、またはデータが消えたように見える場合

プログラムフォルダーを移動しても、別に保存される workspace が移動・削除されることはありません。移動後に空の DB が見える場合、データを再入力せず、まず選択中の workspace を確認してください。別のコンピューターへデータを移す場合は **Full copy / transfer** を使用します。

## Backup が開かない、または restore に失敗する場合

稼働中の workspace 上へ backup を手動展開したり、SQLite ファイルを個別に置き換えたりしないでください。Taxo から新規/空のフォルダーへ復元します。アーカイブ破損、integrity 検証失敗、必要な管理ファイル欠落の場合は、別の検証済み backup を使用してください。Taxo はこの種の欠落を隠さず報告します。

## Logs と安全に共有できる診断情報

技術ログは workspace の `Logs` フォルダーにあります。エラー時は `Taxo_errors.log` も確認してください。通常は Taxo バージョン、OS/アーキテクチャ、正確な手順、エラー文/スクリーンショット、該当 log で十分です。公開 issue に実運用 SQLite DB、スキャン、個人文書を投稿しないでください。


## Stable 10.29-r8 — 更新

- Stable/Latest は **v10.29-r8**、exact product source は `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- GitHub 上の Stable asset のファイル名はクリーンな `Taxo_v10_29_r8_...` 形式ですが、公開済みの **portable ZIP** を展開すると、最上位フォルダー名にはまだ `candidate_r8` が含まれます。これは最終 release-readiness 監査で確認された 10.29-r8 の既知のパッケージング問題です。`Taxo.exe` / `Taxo.app` 自体のバージョンは引き続き 10.29-r8 です。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r8 ではデータ移行は不要です。
