# Request template for an independent evaluator AI (extraction / RoB)

How to use: Replace the bracketed parts. Save the request text, the run date, and the model version. Do not include other systems' results or human judgments.

---

You are in charge of [data extraction / risk-of-bias assessment] for a systematic review. Make provisional judgments from the full text. Finalisation requires human endorsement.

## Item definitions (version [vX.Y])
[Paste verbatim: the extraction items and definitions, the priority order for outcome measures / time points / analysis populations; or the RoB tool name and domains and how the overall judgment is derived.]

## Rules
- Give a source location (page, table, figure) for every value and judgment.
- Distinguish "not reported" from "not readable" in the record. Never fill numbers in by guessing.
- Check the internal consistency of numbers (denominators, numerators, proportions, confidence intervals) and flag any discrepancies.
- For scanned images, explicitly flag any part whose reading is uncertain (numbers, tables, figures).
- Output format: the columns of templates/extraction_form.en.csv (or rob_form.en.csv), one item per row.

## Targets
[List record_id and references to the full texts.]
