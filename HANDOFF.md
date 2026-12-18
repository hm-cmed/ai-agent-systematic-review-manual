# 運用主担当の引き継ぎ / Operational handoff

**非公開のプロジェクト内で複製してください。** 独立評価者には配布しません。パスワード、トークン、患者情報を記入しません。Keep this copy private to authorized leads. Exclude credentials and identifying data. Never pass it to independent evaluators.

## 交代時の記録 / State at transfer

| 記録項目 / Field | 記入欄 / Value |
|---|---|
| プロジェクトID、時点・タイムゾーン / Project ID and timestamp with zone | |
| 旧・新担当、書込権の切替時刻 / Outgoing and incoming owners, write cutoff | |
| 手順書のコミット、プロトコル版 / Manual commit and protocol version | |
| 承認済み基準の版、承認記録、変更と再判定対象 / Criteria, approval, changes and affected IDs | |
| 台帳正本の場所、版またはハッシュ、最終反映ID / Ledger location, revision or hash, last update | |
| 方法記録、全文索引、原回答、抽出・RoBの保存先 / Log, full-text index, runs, extraction and RoB paths | |
| 未決事項、判断者、送信許可と利用条件 / Pending approvals, owners, service restrictions | |
| 次の作業、担当、期限、再開条件 / Next action, owner, deadline and restart conditions | |

## 工程別の残件 / Open work

| 工程・担当 / Stage and owner | batch_id・run_id | 対象数 / Total | 完了 / Done | 保留 / Pending | 未着手 / Unstarted | 該当ID・理由 / IDs and reasons |
|---|---|---:|---:|---:|---:|---|
| | | | | | | |

1. 旧担当は更新を止めて、書込中の処理と未反映分を記録。新担当は正本の版、権限、利用条件、基準を再確認します。
2. 各工程内で完了＋保留＋未着手＝対象数を照合。工程をまたいで合算しません。重複、関連報告、未回答、既存PDFと人の入力列を再点検します。
3. 版違い・同時編集・件数差があれば、その範囲の書込を止め、差分を人へ提示します。合意後に新担当だけが更新し、再読して方法記録に残します。

Freeze outgoing writes and list in-flight jobs. Confirm the authoritative version, permissions, terms and criteria. Reconcile totals within each stage, including duplicate links, missing responses, existing PDFs and human entries. Pause affected writes on conflicts and show differences to the owner. After resolution, only the new lead writes, reads back and logs the change.
