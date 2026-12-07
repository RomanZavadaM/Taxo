# レポートと印刷

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r8 — 小さい viewport での車両書類レポート

**車両書類の状態** では、日付、2つのフィルター、概要、操作を別々の行に配置し、deterministic Tk 900×540 stress viewport でも確認済みのコントロールへ到達できるようにしました。レポートデータ、書類期限ルール、PDF/XLSX 内容、ファイル名 helper、storage は変更されず、#556 は実機 DPI とより広い手動 UI 受け入れ確認のため継続します。


## 10.28-r5 — レポート保存フローの統一

P-5、**車両文書状態**、勤務時間レポートでは、まず **PDF — 印刷用** または **Excel — 編集用** を選び、その後 1 つの **保存…** 操作を使います。P-5 の **最後を開く** は現在選択されている形式の最新ファイルを開きます。Control №340 の保存ダイアログ表記も統一しました。レポート内容と計算は変更していません。

Taxo は勤務表、スケジュール、人員、運転者の作業/休息管理、60日記録、運行票、活動証明、車両文書状態などを PDF/Excel で生成します。

存在しない実績を作りません。PDF は印刷向け、Excel は提供される場合の管理された編集/分析向けです。公式利用前に確認します。紙署名とスキャンは別事実です。生成 Output は自動的にソース文書になりません。

人員スケジュールは対象者を明示選択します。車両文書レポートは基準日を使い、ローカル管理と公的レジストリ照合は別です。

PDF/画像は内部表示でき、DOCX は必要に応じ外部アプリで開きます。生成ファイルがない場合は所有レコードから再生成します。

## 車両文書レポートのファイル名 — 10.27-r7
PDF/XLSX の推奨ファイル名に、基準日、車両範囲（運行中/全車両）、状態範囲（問題・警告/全状態）が含まれるようになりました。レポート内容とフィルター動作は変わらず、異なる選択が同じ名前で保存される衝突だけを防ぎます。

## Control №340 PDF ファイル名 — 10.27-r8
**Control №340 / 1人の運転者バランス**で提案される PDF ファイル名は、従来の `Аналіз_340_<氏名>_YYYY_MM.pdf` から `Контроль_340_YYYY-MM_<氏名>.pdf` に変更されました。計算、PDF 内容、レポートデータは変更されず、提案ファイル名のみが整理されています。


## 簡易月間勤務表のファイル名フォールバック — 10.27-r9
氏名が空の単一従業員について、Taxo は PDF/XLSX ファイル名に `ID-...` を提案しなくなりました。人事番号があれば `працівник-<人事番号>`、なければ `працівник-<Taxo-ID>` を使用します。氏名あり従業員と複数従業員のファイル名、データ、文書内容は変更されません。

## 編集用 DOCX コピーのファイル名 — 10.27-r10
Taxo は `<元の名前>_копія-для-редагування.docx` を提案し、元のパスがない場合は `Підготовлений_документ_копія-для-редагування.docx` を使用します。文書、snapshot、登録、カタログ、保存は変更されません。

## ルートスケジュールのアーキテクチャ — 10.28-r3
10.28-r3 ではレポート内容や印刷ルールは変更していません。ルートポイントの parser/serializer と共有時間ヘルパーを `main.py` から `src/taxo/route_schedule.py` へまとめて移し、`time_to_minutes` の重複を避けました。従来の `main.<name>` API は維持されます。運行票のルート値、日付またぎ、DB/schema、plan/fact、storage、公式ウクライナ語フォームは変更されません。

## 準備済み DOCX のファイル名 — 10.28-r2
提案 DOCX ファイル名は `<タイトル>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx` となり、内部 snapshot ID を表示しません。古い/不正な時刻には `дата-невідома` を使用します。Snapshot、provenance、登録、保存、DOCX 内容は変更されません。

## Prepared PDF ファイル名 — 10.28-r2
管理された prepared-document PDF コピーには `<タイトル>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf` を提案します。古い日時を読めない場合は `дата-невідома` を使用します。内部文書 ID は表示されず、PDF 内容と provenance は変更されません。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
