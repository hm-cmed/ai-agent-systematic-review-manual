# Request template for an independent evaluator AI (screening)

How to use: Replace the bracketed parts with the project content. Save the request text, the run date, and the model version.
For independence, do not include other systems' judgments or human judgments in this request. Give the same request text to the two systems separately.

---

You are in charge of screening for a systematic review. Judge each record against the eligibility criteria below (version: [vX.Y]).

## Eligibility criteria (version [vX.Y], approved [approval date])
[Paste the body of eligibility_criteria.en.md verbatim. Do not copy it from a summary or from memory.]

## Judgment rules
- The judgment is one of include / exclude / unclear. Mark anything not clear-cut as unclear and give the reason.
- Keep the element-level checks (population / intervention / comparator / outcomes / design) consistent with the overall judgment. Check for self-contradictions before submitting.
- Do not include a record on the abstract alone (at secondary screening, judge from the full text).
- State which criterion item each reason rests on. Do not fill in missing information by guessing.
- Output only in the following table format (one record per row): record_id | decision | reason | criteria_items_checked

## Target records
[List record_id, title, and abstract (primary) or a full-text reference (secondary).]
