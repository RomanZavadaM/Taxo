# Taxo 製品ステータス

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。

> **Stable assets:** release maintenance 後、公開済み 10.29-r1 ファイルは `candidate` のない整理された名前を使用します。version/tag/exact product source は不変で、7 個の ZIP/EXE asset は再ビルドせず ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
<!-- TAXO_RELEASE_STATE_END -->

## 10.28-r5 — レポート UX と用語
- P-5: 形式選択 + 1つの **保存…** + 1つの **最後を開く**。
- 車両文書状態: 形式選択 + 1つの **保存…**。
- 選択した従業員および legacy 勤務時間レポート: 形式選択 + 1つの **保存…**。
- Control №340 の保存表記を統一しました。
- 内容/計算、DB/schema、plan/fact、storage/backup、ファイル名 helper、navigation route は変更していません。
- Stable/Latest は v10.28-r3、r5 は Current Test です。

**Stable / Latest:** **10.29-r1**、exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、変更なしの 8 assets、prerelease=false、GitHub Latest。Stable promotion #47826029577 SUCCESS。 **Previous Stable / rollback:** 10.28-r3。

## 10.28-r4 — duration-value アーキテクチャ
- 7 個の duration helper を `main.py` から `src/taxo/duration_values.py` へ移動しました。
- 既存の `main.<name>` アクセスは import/re-export で維持します。
- `main.py`: 15,473 → **15,414** 行。
- UI/業務動作、DB/schema、plan/fact、storage/backup、ユーザーデータ、公式ウクライナ語出力は変更していません。
- Stable/Latest は v10.28-r3、r4 は以前の Test、r5 が Current Test です。

## 10.28-r3 — ルートスケジュールのアーキテクチャ
- `time_to_minutes`、`parse_hhmm`、`ROUTE_POINT_TYPES`、`parse_route_schedule_text`、`route_schedule_to_text` をまとめて `src/taxo/route_schedule.py` へ移動しました。
- 従来の `main.<name>` は import/re-export で維持されます。
- `main.py`：15,580 → 15,473 行、no-growth guard は 15,473。
- 新モジュールは Tk に依存せず、`main` を import しません。
- UI/業務動作、DB/schema、plan/fact、storage/backup、ユーザーデータ、公式ウクライナ語出力フォームは変更していません。
- Issue #290 は今後の段階的なモジュール化のため OPEN のままです。

## 10.28-r2 — prepared PDF ファイル名
- 提案ファイル名に内部文書 ID の suffix を含めません。
- 形式: `<タイトル>_YYYY-MM-DD_HH-MM-SS_редакція-N.pdf`。
- 古い/不正な日時: `дата-невідома`。
- PDF 内容、provenance、catalog/store/index、DB/schema、plan/fact は変更されません。
- より広いファイル名 UX のため Issue #164 は引き続き OPEN です。

## 10.28-r2 — 準備済み DOCX のファイル名
- 内部 `snapshot_id` を提案ファイル名に表示しません。
- 形式: `<タイトル>_YYYY-MM-DD_HH-MM-SS_редакція-N.docx`。
- 古い/不正な時刻: `дата-невідома`。
- エクスポート画面は検証済み `created_at + edit_revision` を使用します。
- snapshot/provenance、store/index/catalog、DB/schema、DOCX 内容は変更されません。
- Issue #164 は OPEN のままです。
## 10.27-r10 — 編集用 DOCX コピーのファイル名
- ユーザー向けの `_edit` と `Taxo_document_edit.docx` を削除;
- 元ファイル既知: `<名前>_копія-для-редагування.docx`;
- fallback: `Підготовлений_документ_копія-для-редагування.docx`;
- DOCX 内容、snapshot、カタログ/保存、DB/スキーマ、計画/実績は変更なし;
- Issue #164 は引き続き OPEN です。

## 10.27-r9 — 簡易月間勤務表のファイル名フォールバック
- 氏名がない単一従業員には `ID-...` を提案しません。
- 人事番号がある場合: `працівник-<人事番号>`。
- 氏名も人事番号もない場合: `працівник-<Taxo-ID>`。
- 氏名あり従業員、複数従業員、勤務表データ、PDF/XLSX 内容、DB/スキーマ、計画/実績、保存/バックアップは変更されません。
- より広い UX/レポート命名作業のため Issue #164 は引き続き OPEN です。

## 10.27-r8 — Control №340 のファイル名
- 提案 PDF ファイル名: `Контроль_340_YYYY-MM_<氏名>.pdf`;
- 従来の `Аналіз_340_<氏名>_YYYY_MM.pdf` は提案されません。
- 計算、PDF 内容、運転者/月の選択、DB/schema、plan/fact、storage/backup は変更されません。
- Issue #164 はより広い UX/レポート名改善のため OPEN のままです。

## 10.27-r7 — 車両文書状態レポートのファイル名
- ファイル名に基準日、車両範囲、状態範囲を含みます。
- 稼働中/全車両 × 問題/すべての 4 組合せは異なる読みやすい PDF/XLSX 名になります。
- レポート内容/フィルター、DB/schema/business/storage/backup は変更しません。
- Issue #164 はより広い UX/レポート命名作業のため OPEN のままです。

## 10.27-r6 — 狭いウィンドウの参加者 UI
- 選択ヒントと編集 identity の折返しは実際の幅に追従します。
- live Tk regression は picker 760×520 と edit dialog 520×240 を確認します。
- 主要ボタンは表示され、ダイアログ境界内に残ります。
- DB/schema/business/storage と公式ウクライナ語出力は変更されません。
- Issue #556 はより広い手動 DPI/ナビゲーション受入用に OPEN のままです。

## 10.27-r5 — P-5 ファイル名の対象範囲
- アクティブのみ: `Табель_П5_YYYY-MM_активні-працівники.*`;
- 全従業員: `Табель_П5_YYYY-MM_усі-працівники.*`;
- 提案されるファイル名だけが変わり、P-5 内容、plan/fact、DB/storage/backup は変わりません;
- Issue #164 は広い UX ラインのため OPEN のままです。

## 10.27-r4 — 参加者編集の保護
- 役割/メモ保存直前にアクティブな命令を再確認します。
- レジストリ選択変更後、古い編集ダイアログは以前の命令へ書き込めません。
- 追加/検索/編集/削除/再オープン/preview/DOCX/PDF/JPG/backup→restore の既存カバレッジを維持します。
- DB/schema、plan/fact、storage、固定 participant snapshot の変更なし。
- Issue #553 は所有者の明示的受入後、completed として CLOSED です。

Taxo は人員/運転者、労働時間の計画/実績、ルート/運行票、命令、文書通信、安全教育/実習、車両/文書、STOIR、アナログタコグラフ、レポート、文書保存、バックアップ/復元を含みます。

統合文書カタログは各モジュール所有のファイルを第二の物理 DB を作らず表示します。OCR/AI は ANALYZE → PROPOSE → REVIEW → 明示的 APPLY のみです。

## ローカライズ
runtime UI と Windows/Windows 7 インストーラーは uk/en/de/es/fr/ko/ja/zh-CN をサポートします。ローカライズは表示専用で、保存された canonical 業務値、自由入力のユーザーデータ、公式ウクライナ語出力文書を暗黙に書き換えたり翻訳したりしません。
