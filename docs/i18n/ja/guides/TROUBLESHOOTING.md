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

- Stable/Latest は **v10.29-r1**、exact product source は `f91b204013de3eed8ce475dd88cfb422e39dffdf`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- 公開済み Stable パッケージは内部用 `candidate` 表記のない `Taxo_v10_29_r1_...` 名を使用します。7 個の ZIP/EXE/START asset は再ビルドせず同じ asset ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r1 ではデータ移行は不要です。
