# トラブルシューティング

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-05:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r7**、exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`、8 assets で、START 1929/1929、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47552575001 SUCCESS です。r7 は **「セクション」** メニューを人事 navigation と統一します。通常 navigation には **「従業員」** → 登録 の canonical route だけを残し、重複した **「勤務表」** と **「運転者スケジュール」** の section entry はこのメニューからのみ削除します。legacy/core/service route と実機能は従業員/compatibility route 経由で保持されます。DB/schema、plan/fact、計算、storage/backup、レポート内容、ファイル名 helper、公式フォームは変更していません。
<!-- TAXO_RELEASE_STATE_END -->

**起動しない:** 完全パッケージを展開/インストールし、START.bat を ZIP 内から実行しません。

**ワークスペースを開けない:** パス、書込権限、ロックを確認します。同期フォルダーは同期完了を待ち、並行使用を避けます。

**文書コピーがない:** DB のパスだけでは実体を保証しません。管理ストレージと完全バックアップを確認し、原本/バックアップがなければ元ファイルを再構成できません。

**レポートに実績がない:** 計画と実績は別です。実績を入力/確認するか、明示的に計画利用を許可します。

**言語が変わらない:** 10.27-r3 は再起動後に保存言語を適用します。

**インストーラー言語が違う:** 再起動し 8 言語から選択します。アプリ言語は Taxo 内で別に選びます。

更新後、起動、ワークスペース、役割、車両文書、勤務一日、カタログ、バックアップ/復元を確認します。

## Stable 10.28-r3 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
