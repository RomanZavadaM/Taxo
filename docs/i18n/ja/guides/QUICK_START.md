# クイックスタート — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-05:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r5**、exact product source `0e225accbfcf37a19fffc6e6608a8e1e351967e7`、8 assets で、START 1918/1918、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47532974349 SUCCESS です。r5 はレポート UX を **形式を選択 → 1つの「保存…」操作**に統一します。P-5、車両文書状態、勤務時間レポートが対象で、P-5 の「最後を開く」も選択形式に従います。Control №340 の表記も統一しました。計算、DB/schema、plan/fact、storage/backup、ファイル名 helper、navigation route は変更していません。
<!-- TAXO_RELEASE_STATE_END -->

通常作業には **Stable/Latest 10.28-r3** を使用します。Current Test は **v10.28-r4** です。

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
