# 2. The Ledger and Parallel Work

## Why parallel work

Review stages do not finish at the same time. Full-text retrieval starts before screening ends; extraction starts before all full texts arrive; progress differs greatly by person.

- Waiting for everything takes too long, and some items may never finish (unobtainable papers, unanswered author queries, a stalled assignee).
- Working in parallel is efficient, but **every file advances in a half-finished state, and duplicates and inconsistencies appear everywhere**. At a scale of thousands of records, tidying this up is beyond human capacity.

Having the resident AI agent do that tidying is the core of this approach.

## Ledger design

- **One row per record**, covering all search results. Excluded records are kept, with reasons.
- Example columns: ID, bibliographic data, duplicate status, screening judgments (per AI system), human check / date / correction, full-text availability and location, full-text judgment, final judgment, extraction and RoB progress.
- **Separate human-input columns from AI-aggregation columns.** The AI never overwrites human input (governance rule 1, [Chapter 1](01-operational-model.md)).
- Share the ledger as **the same cloud file for everyone**. With several people involved, progress differs greatly by person, but a shared ledger lets both humans and the AI see progress on the same screen, so reminders and reallocation can be based on facts.

## What humans do

- Enter their assigned work directly into the shared ledger (no local copies).
- Flag uncertain records as "needs consensus" rather than finalizing them alone.
- Respond to progress reports by addressing causes of stalls (unobtainable items, ambiguous criteria, workload).
- Approve changes to column definitions and operating rules.

## What the AI does

- **Resolve duplicates**: duplicate records of the same paper, multiple reports of the same trial, duplicate saved files — detect them and propose linkage/merging.
- **Detect inconsistencies**: contradictions between judgments and reasons, count mismatches (flow-diagram numbers vs. actual ledger counts), and remaining blank fields.
- **Visualize progress**: regular stage-by-person progress tables, reporting where work is stalled.
- **Follow criterion changes**: when an interpretation changes, list records decided under the old interpretation for re-judgment.
- Report interim and final tallies distinctly; never present interim numbers as final.

## Practical points

- Always verify counts against actual numbers before reporting. Add up the figures from each file before stating a total.
- Distinguish "blank" from "excluded." A stage with blanks remaining is not complete.
- Close out unobtainable/undecidable items with recorded reasons; do not leave them in the ledger forever.
