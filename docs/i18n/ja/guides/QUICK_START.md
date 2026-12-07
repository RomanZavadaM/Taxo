# クイックスタート — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** Stable/Latest は **v10.28-r3**。Current Test は **v10.28-r10**、exact product source `19d4ce48f0bfd5df5a71e6eb5fef955a8b4d92eb`、8 assets、START 1944/1944、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47789161383 SUCCESS。r10 は Issue #290 の限定的なアーキテクチャ抽出で、`_merge_dt_intervals` と `_subtract_dt_intervals` を `main.py` から `src/taxo/datetime_intervals.py` へ移動し、`main.py` は 15,172 → 15,141 行。UI/DB/schema/plan/fact/attestation rules/storage/backup/公式帳票/ユーザー動作は変更なし。Issue #290 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

通常作業には **Stable/Latest 10.28-r3** を使用します。Current Test は **v10.28-r8** です。

Windows は Setup/Portable、Windows 7 SP1 x64 は専用 Windows7_x64、macOS は arm64/x86_64 を提供します。START.bat は主にソース試験用です。ZIP 内から直接実行せず、全体を展開してください。

初回起動で `TaxoData` など別ワークスペースを選びます。DB、文書、スキャン、バックアップ、Output、ログが保存されます。

会社 → 従業員/運転者 → 車両 → ルート → 文書番号 → 計画 → 労働時間の順に設定します。実運用、大量変更、更新前にバックアップしてください。

Stable 10.28-r3 はウクライナ語、英語、ドイツ語、スペイン語、フランス語、韓国語、日本語、簡体字中国語をサポートします。メニューの **言語** から選択し、保存後の再起動で適用します。ローカライズは表示のみを変更し、業務データや公式ウクライナ語出力様式を書き換えません。

SMB/NAS はワークスペースロックに従います。OneDrive/Dropbox/Google Drive は一台目の Taxo を閉じ、同期完了後に二台目で開きます。

更新後、起動、ワークスペース、役割、勤務一日、車両文書、文書カタログ、バックアップ/復元を確認します。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- 10.28 ラインでは、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
