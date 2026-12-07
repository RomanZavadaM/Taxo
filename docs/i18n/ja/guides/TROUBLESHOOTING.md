# トラブルシューティング

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

**起動しない:** 完全パッケージを展開/インストールし、START.bat を ZIP 内から実行しません。

**ワークスペースを開けない:** パス、書込権限、ロックを確認します。同期フォルダーは同期完了を待ち、並行使用を避けます。

**文書コピーがない:** DB のパスだけでは実体を保証しません。管理ストレージと完全バックアップを確認し、原本/バックアップがなければ元ファイルを再構成できません。

**レポートに実績がない:** 計画と実績は別です。実績を入力/確認するか、明示的に計画利用を許可します。

**言語が変わらない:** 10.27-r3 は再起動後に保存言語を適用します。

**インストーラー言語が違う:** 再起動し 8 言語から選択します。アプリ言語は Taxo 内で別に選びます。

更新後、起動、ワークスペース、役割、車両文書、勤務一日、カタログ、バックアップ/復元を確認します。

## Stable 10.29-r1 — 更新

- Stable / Latest は **v10.28-r3**、exact product source は `18a3109524e5ca935d05e89f65baf6f9171d1747`、検証済み asset は 8 個です。
- v10.27-r4 と比べ、r1/r2 は準備済み DOCX/PDF の提案ファイル名から内部 ID を除き読みやすくし、r3 はアーキテクチャのみで route schedule/time helper を `src/taxo/route_schedule.py` へ移します。
- r3 は UI/業務動作、DB/schema、plan/fact、workspace/storage、ユーザーデータ、公式ウクライナ語出力フォームを変更しません。
- workspace データは release の外部にあります。更新前に backup を作成してください。データ移行は不要です。
