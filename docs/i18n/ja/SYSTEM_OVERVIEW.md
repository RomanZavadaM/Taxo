# Taxo システム概要

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-08:** **Stable/Latest = v10.29-r1**、正確なソースは `f91b204013de3eed8ce475dd88cfb422e39dffdf`、クリーンな名前の Stable アセットは 8 個です。**Current Test = v10.29-r3**、不変の正確なソースは `8aaf225787548759f9e2c31416a16d9e1c809159`、8 アセット、prerelease=true。START **1968/1968 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS、publisher #48076529394 / run #153 SUCCESS。r3 は Issue #290 の小さな動作維持型の分割で、`monthly_shift_report_filename`、`_monthly_shift_print_cell`、`_split_month_days_a4` を `main.py` から `src/taxo/monthly_shift_values.py` へ移しました。`main.py` は 15,120 → 15,057 行です。UI、DB/schema、plan/fact、計算・レポート内容、storage/backup、公式帳票、ユーザーデータは変更されていません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

## Historical Current Test 10.28-r8 — 小さい viewport での車両書類レポート

**車両書類の状態** では、日付、2つのフィルター、概要、操作を別々の行に配置し、deterministic Tk 900×540 stress viewport でも確認済みのコントロールへ到達できるようにしました。レポートデータ、書類期限ルール、PDF/XLSX 内容、ファイル名 helper、storage は変更されず、#556 は実機 DPI とより広い手動 UI 受け入れ確認のため継続します。


## Historical Current Test 10.28-r6 — レポート保存フローの統一

P-5、**車両文書状態**、勤務時間レポートでは、まず **PDF — 印刷用** または **Excel — 編集用** を選び、その後 1 つの **保存…** 操作を使います。P-5 の **最後を開く** は現在選択されている形式の最新ファイルを開きます。Control №340 の保存ダイアログ表記も統一しました。レポート内容と計算は変更していません。

Taxo は運送事業者向けデスクトップ情報システムです。人員、車両、スケジュール、労働時間、運行票、命令、文書通信、安全教育、文書、整備、タコグラフ、レポート、バックアップを一つのワークスペースで扱います。

## 主なモジュール
1. **人員** — 従業員カード、期間付き役割、文書、有効期限、計画、勤務実績、レポート。
2. **運転者と労働時間** — 計画/実績、分割勤務、運転/作業/休息、60日記録、活動証明。
3. **車両** — 車両カード、走行距離、文書、管理コピー、ローカル文書管理、TCC 割当。
4. **運行** — ルート、運行票、明示的な運転者–車両ペア、命令、参加者。
5. **文書** — テンプレート、準備済み DOCX/PDF、改訂、紙署名、任意スキャン、論理フォルダー、ソース所有を保つ統合カタログ。
6. **文書通信** — 受信/送信、番号、添付、実送受信、期限、案件、関連チェーン。
7. **教育・実習** — 標準プログラム、計画、従業員一覧、準備文書、実施証拠。
8. **STOIR** — 整備/修理、依頼、管理ファイル。
9. **タコグラフ** — アナログチャート、認識候補、手動確認、レポート。
10. **バックアップ** — 軽量バックアップとワークスペース全体の移行/復元。

## 保存
プログラムと作業データは分離されます。ワークスペースには SQLite、管理文書コピー、スキャン、Output、バックアップ、アーカイブ、ログがあります。

## ローカライズ
10.27-r3 は uk/en/de/es/fr/ko/ja/zh-CN の表示ローカライズを追加します。保存業務値の正規言語はウクライナ語です。ウクライナ語の公式出力様式は自動的に翻訳されません。

## 安全境界
自動提案・認識は人による確認が必要です。公的レジストリ、ローカル運用データ、保存ファイルは別の所有元として維持されます。

## Stable 10.28-r3 — アーキテクチャ境界
route schedule/time helper は `src/taxo/route_schedule.py` に属し、従来の `main.<name>` アクセスは import/re-export で維持されます。r1/r2 の prepared DOCX/PDF 提案ファイル名は読みやすく、内部 ID を表示しません。DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームは変更されません。


## Historical Test 10.28-r4 — アーキテクチャ境界
Duration-value 変換 helper は `src/taxo/duration_values.py` に属し、従来の `main.<name>` アクセスは維持されます。`main.py` は 15,414 行です。UI/業務動作およびデータ/保存契約は変更していません。
