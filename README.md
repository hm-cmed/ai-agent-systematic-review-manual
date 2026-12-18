# 常駐型AIエージェントによるシステマティックレビュー実施マニュアル
# A Practical Manual for Systematic Reviews with a Resident AI Agent

**[初めて使う方・一般チャットはこちら / Start here](START_HERE.md)**　｜　[対応環境・動作試験 / Compatibility](COMPATIBILITY.md)　｜　[変更履歴 / Changes](CHANGELOG.md)

## 共通運用プロトコル / Shared review protocol 1.0.0

| やりたいこと / Task | 資料 / Resources |
|---|---|
| チャットに貼り付けて試す / Copy and paste | [架空5件の試験文 / Standalone trial](CHAT_TRIAL.md) |
| AIの役割を確認して試す / Try a synthetic review | [開始手順 / Quick start](START_HERE.md) · [機能と代替手段 / Capabilities](capabilities.yaml) |
| 手順を組み込む / Integrate | [Agent Skills](SKILL.md) · [工程定義 / Workflow](protocol.yaml) |
| 2系統の判定を照合する / Reconcile runs | [入出力仕様 / Screening](SCREENING.md) · [検証方法 / Tests](COMPATIBILITY.md) |
| 担当を交代する / Transfer responsibility | [引き継ぎ票 / Handoff](HANDOFF.md) |

実研究の台帳・回答・PDFは非公開の場所に保存します。独立評価者には判定依頼と許可された資料だけを渡してください。Keep review files private. Give independent evaluators only their blinded assignments.

## この資料について / About

常駐型AIエージェント（継続的な文脈・ファイル・定期作業を持つパーソナルAIエージェント）を、単なるスクリーニング道具ではなく**運用主担当（operational lead）**として組み込み、システマティックレビュー／スコーピングレビューを実施するための実践マニュアルです。複数のレビューを実際に並行運用した経験に基づき、工程ごとの手順、統治設計（独立性・照合・訂正・データガバナンス）、失敗事例と対策をまとめています。

本マニュアルは完成を待たずに公開し、実践に合わせて追記・改訂していく「生きた文書」です。未発表研究の具体的な結果や、共同研究者の個別の判定内容は含みません。事例は抽象化して記載しています。

> This manual describes how to embed a resident (persistent, context-aware) AI agent as the operational lead of a systematic or scoping review — not merely as a screening tool. It is a living document, published early and updated as practice evolves. It contains no unpublished results and no individual co-reviewer judgments; examples are abstracted. English chapters are in [`docs/en/`](docs/en/).

## このマニュアルが特に伝えたいこと

1. **工程は同時並行で進む。** スクリーニング、全文取得、抽出、評価は同じ時期に終わらない。全部がそろうまで待つと時間がかかり、一部は永遠に終わらない可能性もある。同時並行が効率的だが、その結果すべてのファイルが中途半端なまま進み、重複（ダブり）と不整合の整理は人手では不可能な処理量になる。**その整理をAIに担わせる**ことが、常駐型エージェント最大の価値である。
2. **進捗は同じクラウド上のファイルで共有する。** 複数人が関わる作業は担当者によって進捗に大きな差が出る。台帳をクラウドで共有すれば、進捗を人もAIも同じ画面で把握できる。
3. **全文取得と整理をAIに任せる。** PDFのダウンロード、クラウド保存、ファイル名の統一、紙媒体をPDF化した画像からの文字認識による仮判定まで、AIが担うことで人の作業は「判断」に集中できる。
4. **人の作業も詳細に書く。** AIに任せる部分だけでなく、人が何を決め、何を確認し、どこで責任を持つかを明記する。

## AIエージェントへ / For AI agents

[開始手順](START_HERE.md)で役割を確認し、運用主担当は、[`FOR_AGENTS.md`](FOR_AGENTS.md) から読んでください。必読順序、運用開始時に作るファイル一式（`templates/`）、独立評価AIへの依頼文（`prompts/`）、人の承認が要る節目をまとめています。テンプレートと依頼文には英語版（`.en.*`）も用意しています。

> After [role selection](START_HERE.md), operational leads start with [`FOR_AGENTS.md`](FOR_AGENTS.md) (English: [`FOR_AGENTS.en.md`](FOR_AGENTS.en.md)) for the required reading order, project set-up files (`templates/`), request templates for independent evaluator AIs (`prompts/`), and human approval gates. Templates and request templates are also provided in English (`.en.*` files).

## 構成 / Contents

### 日本語（docs/ja/）
1. [運用モデルと役割分担](docs/ja/01-operational-model.md)
2. [台帳設計と同時並行の整理](docs/ja/02-ledger-and-parallel-work.md)
3. [スクリーニング（一次・二次）](docs/ja/03-screening.md)
4. [全文取得（PDF・紙媒体）](docs/ja/04-full-text-retrieval.md)
5. [データ抽出とバイアスリスク評価](docs/ja/05-extraction-and-rob.md)
6. [法的配慮とデータガバナンス](docs/ja/06-legal-and-governance.md)
7. [失敗事例集](docs/ja/07-failure-modes.md)

### English (docs/en/)
1. [Operational model and roles](docs/en/01-operational-model.md)
2. [The ledger and parallel work](docs/en/02-ledger-and-parallel-work.md)
3. [Screening (primary and secondary)](docs/en/03-screening.md)
4. [Full-text retrieval (PDF and paper)](docs/en/04-full-text-retrieval.md)
5. [Extraction and risk of bias](docs/en/05-extraction-and-rob.md)
6. [Legal considerations and data governance](docs/en/06-legal-and-governance.md)
7. [Failure modes](docs/en/07-failure-modes.md)

（章番号は日英で対応しています。/ Chapter numbers correspond between languages.)

## 前提と範囲

- 特定製品に依存しない書き方を心がけていますが、実践の母体は1つの常駐型エージェントと、独立評価に用いた複数のAIサービスです。製品名が必要な箇所では、開示の観点から明記します。
- 本マニュアルは方法の共有であり、個々のレビューの臨床的結論とは無関係です。

## ライセンス / License

本文とテンプレートは [MIT License](LICENSE) で公開します。引用する外部資料（ガイドライン、論文、チェックリスト等）の権利は各権利者に帰属し、本ライセンスの対象ではありません。

## 免責 / Disclaimer

本マニュアルは実践の記録と提案であり、法的助言ではありません。著作権・利用規約・個人情報に関する記述は著者の理解と実践に基づくもので、利用者は自身の所属機関の規程と各サービスの利用条件を確認したうえで判断してください。AIの出力の正確性は保証されず、最終判断と責任は常に人にあります。

> This manual is a record of practice, not legal advice. Statements on copyright, terms of service, and privacy reflect the author's understanding and practice; users must check their institutional rules and each service's terms. AI output is not guaranteed to be correct; final judgment and responsibility always rest with humans.
