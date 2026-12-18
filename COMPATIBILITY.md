# 対応環境と確認方法 / Compatibility and checks

2026-12-18 · Protocol 1.0.0

入口の対応と、研究作業の実行能力は別々に確認します。URLを送っただけで全ファイルが読み込まれる保証はありません。Verify file access and operational capabilities separately. A URL alone may not load repository instructions.

| 環境 / Environment | 入口・手動での代替 / Entry and fallback | 確認範囲 / Evidence |
|---|---|---|
| [Codex](https://developers.openai.com/codex/guides/agents-md/) | [AGENTS.md](AGENTS.md) | 本作業環境でファイル読取とローカル試験。自動検出は未試験 / Local checks only |
| [Claude Code](https://code.claude.com/docs/en/memory) | [CLAUDE.md](CLAUDE.md) imports AGENTS.md | 公式仕様を参照、実機未試験 / Docs only |
| [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) | [GEMINI.md](GEMINI.md) imports AGENTS.md | 公式仕様を参照、実機未試験 / Docs only |
| [GitHub Copilot](https://docs.github.com/en/copilot/reference/custom-instructions-support) | [Repository instructions](.github/copilot-instructions.md) or AGENTS.md, depending on the client | 公式仕様を参照、実機未試験 / Docs only |
| [Agent Skills](https://agentskills.io/specification) | [SKILL.md](SKILL.md) と関連資料を含むフォルダ全体 / Entire repository folder | ファイル構成・メタデータを点検 / Local structural checks |
| 通常チャット・ローカルLLM / Other clients | [START_HERE.md](START_HERE.md) を貼り付け、必要資料を添付 / Paste and attach relevant files | 製品別の試験が必要 / Test each client |

Agent Skillsでは最上位フォルダ名を `ai-agent-systematic-review-manual` にします。GitHubのZIPを展開した場合は末尾の `-main` を外します。ツールの設定によっては手動の登録が必要です。For Agent Skills, match the folder name to the skill name, removing any archive suffix. Follow the host's installation procedure.

## ローカル試験 / Local test

Python 3.10以上。展開したリポジトリのルートで実行。必要に応じて仮想環境を使います。依存パッケージの導入後はオフラインで動作し、台帳には書き込みません。Run from the repository root with Python 3.10+ in an isolated environment. After dependency installation, these checks run offline and leave the ledger untouched.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python scripts/check_screening.py tests/fixtures/request.json tests/fixtures/a.json tests/fixtures/b.json
```

**期待値 / Expected**　テスト用の架空5件。両回答4件、一致2件（S1、S2）、不一致2件（S3、S4）、片方未回答1件（S5）。S4の模擬Bには意図的な矛盾があります。5 requested, 4 paired, 2 agree, 2 disagree, 1 pending. S4 is flagged in run sim-b. Raw agreement 2/4. These are software fixtures, not model performance.

## AIごとの試験 / Test each client separately

1. 新しい会話で、[開始手順](START_HERE.md)の簡易試験を行います。評価者には解答例とこのページを見せません。Use an isolated session without fixture answers or this page.
2. 人または運用主担当が、ID欠落、版、必須項目、根拠、未回答の扱いを照合します。模擬Bの誤りの再現を求めません。The lead checks completeness and format. Do not ask a model to reproduce planted errors.
3. 実行日・製品・モデル版・利用環境・手動補助・未試験機能を方法記録へ残します。試験合格は個々の研究での妥当性やデータ持出しの許可を意味しません。Log version, date, environment, manual steps and gaps. Validate each study and confirm permissions separately.
