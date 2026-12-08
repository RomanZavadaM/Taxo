# クイックスタート — Taxo

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-08:** **Stable/Latest = v10.29-r1**、exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、整理済み名称の Stable assets 8 個です。**Current Test = v10.29-r2**、exact immutable source `a91e96f5ebac7c792f7358156914079babd7a669`、8 assets、prerelease=true。exact-source START **1961/1961 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS、publisher #48036247867 SUCCESS。r2 は Issue #290 の限定的な behavior-preserving ステップで、`MONTH_NAMES_UA`、`fmt_date`、`month_dates`、`month_name_ua` を `main.py` から `src/taxo/calendar_values.py` へ分離し、`main.py` は 15,141 → 15,120 行になりました。UI、DB/schema、plan/fact、レポート、storage/backup、公式帳票、ユーザーデータは変更ありません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->


Windows は Setup/Portable、Windows 7 SP1 x64 は専用 Windows7_x64、macOS は arm64/x86_64 を提供します。START.bat は主にソース試験用です。ZIP 内から直接実行せず、全体を展開してください。

初回起動で `TaxoData` など別ワークスペースを選びます。DB、文書、スキャン、バックアップ、Output、ログが保存されます。

会社 → 従業員/運転者 → 車両 → ルート → 文書番号 → 計画 → 労働時間の順に設定します。実運用、大量変更、更新前にバックアップしてください。

Stable 10.29-r1 はウクライナ語、英語、ドイツ語、スペイン語、フランス語、韓国語、日本語、簡体字中国語をサポートします。メニューの **言語** から選択し、保存後の再起動で適用します。ローカライズは表示のみを変更し、業務データや公式ウクライナ語出力様式を書き換えません。

SMB/NAS はワークスペースロックに従います。OneDrive/Dropbox/Google Drive は一台目の Taxo を閉じ、同期完了後に二台目で開きます。

更新後、起動、ワークスペース、役割、勤務一日、車両文書、文書カタログ、バックアップ/復元を確認します。

## Stable 10.29-r1 — 更新

- Stable/Latest は **v10.29-r1**、exact product source は `f91b204013de3eed8ce475dd88cfb422e39dffdf`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- 公開済み Stable パッケージは内部用 `candidate` 表記のない `Taxo_v10_29_r1_...` 名を使用します。7 個の ZIP/EXE/START asset は再ビルドせず同じ asset ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r1 ではデータ移行は不要です。
