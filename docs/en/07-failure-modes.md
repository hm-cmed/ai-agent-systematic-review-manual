# 7. Failure Modes

This chapter records, in abstracted form, the patterns of failures and corrections that actually occurred in practice. New cases will be added over time.

## Misreading the criteria

- **Self-contradiction between element checks and the overall judgment**: domain-by-domain judgments and the overall judgment disagree. Countermeasure: have the AI mechanically check internal consistency of judgments.
- **Reading / not reading outcome reporting as an eligibility requirement**: inclusion/exclusion splits on how a criterion is read. Countermeasure: humans give interpretations for boundary cases and state them explicitly in the criteria version.
- **Mistaking the scope of inheritance from a prior review**: reusing material beyond the permitted scope of inheritance. Countermeasure: state the scope of inheritance explicitly and keep reuse limited.

## Operational errors

- **False interim reports**: an interim report from the person in charge of cross-checking (e.g., "the final judgments have disappeared") was wrong and was overturned by an independent re-reading. Countermeasure: "separate interim cross-checks from completion in verification." Do not convey an assignee's interim report as final information until it has been checked against the actual files.
- **Mid-course change in criteria interpretation**: a clarification of interpretation made it necessary to restore records excluded under the old interpretation to inclusion. Countermeasure: standardize the procedure of identifying the affected scope and making it consistent (identification by the AI, finalization by humans).
- **Misstating counts**: reporting a total without adding it up, and correcting it later. Countermeasure: verify counts against actual numbers, and state a total only after adding up the figures from each file. If you get it wrong, correct it immediately.
- **Mistakenly reporting "not obtained"**: continuing to report literature as unobtained when it had in fact arrived in the shared folder. Countermeasure: say "not obtained" only after checking the whole folder listing against existing files. When a file name and its contents disagree, judge by the contents.
- **Overlooking attachments**: extraction of a compressed file stopped midway and the remainder was overlooked. Countermeasure: after extraction, check the count against what was originally sent.

## Constraints on the model/service side

- **Midway stoppage due to rate limits**: judgments stopped midway, and the scope had to be determined. Countermeasure: record the stopped scope accurately and prepare an alternative system or a resumption plan.
- **Reproducibility risk from versions/settings**: results can change when a model version changes. Countermeasure: save and disclose execution dates, versions, and requests.
- **PDF rendering dropouts**: annotation text and the like dropped out of rendering, making pages look blank. Countermeasure: check text/annotation extraction as well before judging something "not filled in."

## What humans do

- Approve recording failures as patterns and reflecting them in procedures, rather than using them as material for blame.
- Judge the scope needing correction (manuscript, ledger, registration information).

## What the AI does

- Detect failures (inconsistencies, count discrepancies, duplicates) and identify the affected scope.
- Propose corrections and check items to prevent recurrence.
- Verify that corrections are reflected in the final deliverable itself. A correction made during assembly is not complete until it is verified in the final file.
