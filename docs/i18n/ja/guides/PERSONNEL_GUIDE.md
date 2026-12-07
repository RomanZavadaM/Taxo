# 人員管理

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

## Current Test 10.28-r6 の人事ナビゲーション

最上位の **従業員** 入口を1つ使用します。その中で **登録 / 計画 / 勤務表 / レポート** を切り替えます。既存の運転者スケジュールは **従業員 → 計画** から引き続き開けます。互換性のため legacy/core/service route は内部に保持され、従業員データ、plan/fact ルール、計算は変更されません。


## Current Test 10.28-r6 の P-5

人員 → レポートで **PDF — 印刷用** または **Excel — 編集用** を選び、1つの **保存…** を使います。**最後を開く** は選択した形式に従います。P-5 データ、plan/fact 代替ルール、レポート内容は変更していません。

従業員は一度だけ入力します。雇用基本情報と特殊役割は分離され、役割に期間があり履歴を保持します。

対応する公式 XLSX は認識され、適用前にプレビューされます。比較のみ、空欄補完、競合のない変更受入が可能です。外部の空値でローカルデータを自動削除しません。

文書の **必須** と **有効期限管理** は独立です。管理コピーは `Data/EmployeeDocuments` に保存し、古い文書をアーカイブしても要求は消えません。

月次計画は月–金、2/2、3/3、毎日、選択曜日を扱います。詳細計画は役割、正確な時刻、D+、場所、独自サイクルを扱い、実績/不在を黙って上書きしません。運転者ルート計画は別です。

勤務制度が基準時間を定義し、8時間を万能値としません。不在は履歴計画を削除せず優先されます。

P-5 と残高は計画/実績を区別し、実績がない場合に計画を報告へ使うか利用者が明示的に決めます。

## Stable 10.29-r1 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
