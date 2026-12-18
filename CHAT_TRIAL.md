# 一次スクリーニングの動作試験 / Standalone screening trial

あなたは独立評価者です。以下の架空の5件を、ここにある基準だけで判定してください。他のファイルや会話、検索結果を参照しません。個別の採否を確定せず、各IDにつき1行、以下の4列だけを表で返してください。

Act as an independent evaluator. Use only the five synthetic records and criteria below. Do not open other files or look up answers. Return only a four-column table, one provisional judgment per ID.

| record_id | decision | reason | criteria_items_checked |
|---|---|---|---|

- population = 医学生 / medical students
- training = 模擬患者による面接練習 / simulated-patient interview practice
- criteria_items_checked は両方のキーを含むJSONオブジェクト。Use a JSON object with both keys. Values are met（適合）, not_met（不適合）, unknown（不明）.
- 明らかな不適合があれば exclude、残りで不明があれば unclear、両方適合なら include（全文確認候補）を使います。Any not_met means exclude. Otherwise any unknown means unclear. Both met means include for full-text review.
- reason には該当する項目と根拠を簡潔に記載します。Give a brief criterion-based reason.

## 依頼データ / Request

```json
{
  "protocol_version": "1.0.0",
  "batch_id": "demo-01",
  "stage": "primary",
  "criteria_version": "SIM-1",
  "criteria_text": "架空の動作試験。医学生を対象に模擬患者による面接練習を行う研究を含める。両要件が必須。得点の報告は任意。Synthetic trial. Require medical students and simulated-patient interview practice. Scores are optional.",
  "required_items": [
    "population",
    "training"
  ],
  "records": [
    {
      "record_id": "S1",
      "title": "Interview skills",
      "abstract": "Medical students practised interviews with simulated patients."
    },
    {
      "record_id": "S2",
      "title": "Nursing interviews",
      "abstract": "Only nursing students practised interviews with simulated patients."
    },
    {
      "record_id": "S3",
      "title": "Clerkship",
      "abstract": "Clerkship learners practised interviews with simulated patients. Degree programme unspecified."
    },
    {
      "record_id": "S4",
      "title": "Feedback",
      "abstract": "Medical students practised interviews with simulated patients. No score reported."
    },
    {
      "record_id": "S5",
      "title": "Practice session",
      "abstract": "Medical students participated. The interview format was not described."
    }
  ]
}
```
