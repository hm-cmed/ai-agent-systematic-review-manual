# 変更履歴 / Changelog

## 1.0.0 · 2026-12-18

- 共通の開始手順、Agent Skillsと各社向け入口、機能確認、引き継ぎを追加。Added entry files, capability checks and handoff.
- 一次・二次判定のJSON仕様とローカル検証を追加。既存の4列表と33列の台帳を維持。Added screening schemas and checks while retaining four-column replies and the 33-column ledger.
- 旧版からの移行では、過去の要素別判定がない場合は未記録とし、推測で補完しません。Leave unavailable historical checks unrecorded. Keep the review criteria version separate from the protocol version.
