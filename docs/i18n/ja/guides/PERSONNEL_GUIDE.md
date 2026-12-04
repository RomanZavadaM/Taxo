# 人員管理

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-04:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r4**、exact product source `2e08336a507d2599d666b3354870964e8a7f40df`、8 assets で、START 1918/1918、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS です。r4 はアーキテクチャのみの変更で、duration-value helper を `src/taxo/duration_values.py` に移しました。ユーザー動作、DB/schema、plan/fact、storage/backup、ユーザーデータ、公式ウクライナ語出力は変更していません。
<!-- TAXO_RELEASE_STATE_END -->

従業員は一度だけ入力します。雇用基本情報と特殊役割は分離され、役割に期間があり履歴を保持します。

対応する公式 XLSX は認識され、適用前にプレビューされます。比較のみ、空欄補完、競合のない変更受入が可能です。外部の空値でローカルデータを自動削除しません。

文書の **必須** と **有効期限管理** は独立です。管理コピーは `Data/EmployeeDocuments` に保存し、古い文書をアーカイブしても要求は消えません。

月次計画は月–金、2/2、3/3、毎日、選択曜日を扱います。詳細計画は役割、正確な時刻、D+、場所、独自サイクルを扱い、実績/不在を黙って上書きしません。運転者ルート計画は別です。

勤務制度が基準時間を定義し、8時間を万能値としません。不在は履歴計画を削除せず優先されます。

P-5 と残高は計画/実績を区別し、実績がない場合に計画を報告へ使うか利用者が明示的に決めます。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
