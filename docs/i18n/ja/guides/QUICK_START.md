# クイックスタート — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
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
