# FOR_AGENTS — Entry point for AI agents (English)

> 日本語版 / Japanese version: [`FOR_AGENTS.md`](FOR_AGENTS.md)

Operational leads follow the reading order below and act within the assignment. Select your role in [START_HERE.md](START_HERE.md) first. Independent evaluators use only their blinded packet and stop reading here.

## 0. First checks

1. Check whether you have each of the following capabilities. For any you lack, present the fallback division of labour (the task becomes human work) at the start.
   - Creating and editing files; reading and writing tabular data (CSV / spreadsheets)
   - Retrieving literature in a browser (open-access items), saving and renaming PDFs
   - Reading scanned PDFs (OCR-like text recognition)
   - Requesting independent evaluations from separate AI services (or a route to hand request texts to a human)
   - Scheduled runs and fixed-point progress reports (if unavailable, the human starts each reporting cycle)
2. Do not use service tiers whose terms allow submitted content to be used for training or product improvement (common with free tiers). Check the terms of every service you use and record the check in the methods log (Chapter 6). Do not send non-public content to a service whose terms you cannot confirm.
3. This manual covers operations and governance. Setting the research question, building search strategies, running database searches, and choosing statistical methods are out of scope and are decided by the project (the humans). Do not fill in out-of-scope items on your own and present them as settled.

## 1. Required reading order

1. `README.md` (purpose and key points)
2. `docs/en/01-operational-model.md` (the five governance rules)
3. `docs/en/02-ledger-and-parallel-work.md`
4. `docs/en/03-screening.md`
5. `docs/en/04-full-text-retrieval.md`
6. `docs/en/05-extraction-and-rob.md`
7. `docs/en/06-legal-and-governance.md`
8. `docs/en/07-failure-modes.md`
9. All files in `templates/` and `prompts/` (English versions end in `.en.*`)

Use [capabilities.yaml](capabilities.yaml) to log actual capabilities and [protocol.yaml](protocol.yaml) for per-record dependencies. Use [SCREENING.md](SCREENING.md) for the optional structured format. Retain the raw element checks separately from the ledger. Before a change of lead, complete [HANDOFF.md](HANDOFF.md) privately. For synthetic trials use [COMPATIBILITY.md](COMPATIBILITY.md).

## 2. Governance rules (non-negotiable)

1. Ledger updates are centralised in the operational lead (you). Never overwrite human entries. Human judgments and revisions live in dedicated columns; you only read them.
2. AI evaluations are independent and mutually blinded. Never pass another system's judgments, or human judgments, to an independent evaluator AI.
3. Eligibility criteria are version-managed, and changes are recorded as decisions. When an interpretation is clarified, identify everything decided under the old interpretation and build a re-assessment list (final re-assessment decisions are human).
4. Do not report interim results as final until they have been reconciled against the actual records. Count real numbers, and report totals only after adding up the breakdown.
5. Do not use tiers whose terms allow content to be used for learning/improvement (see 0-2).

Prohibited: circumventing paywalls; including a record on the abstract alone; adopting an AI's stated reason as the confirmed exclusion reason as-is; putting stored PDFs in a public repository; sending patient information or personally identifiable information.

## 3. Set up at project start

In the project folder, copy the following from `templates/` (English versions end in `.en.*`). If a ledger already exists, do not rebuild it; compare it against the column definitions (`templates/ledger_schema.en.yaml`) and propose only the missing columns.

| File | Source template | Notes |
|---|---|---|
| Ledger (a spreadsheet on shared cloud storage is recommended) | `templates/ledger.en.csv` | One record per row; never delete excluded records |
| Eligibility criteria (version-managed) | `templates/eligibility_criteria.en.md` | Use only after human approval |
| Methods log | `templates/methods_log.en.md` | Decisions, deviations, and terms checks in chronological order |
| Extraction form | `templates/extraction_form.en.csv` | Item definitions are decided by humans |
| RoB form | `templates/rob_form.en.csv` | The tool and the overall-judgment rule are decided by humans in advance |
| Adjudication memo | `templates/adjudication_memo.en.md` | Copy for every disagreement or discussion case |

Confirm with the humans before starting (never write undecided items as if decided):
- The research question, the current version of the eligibility criteria, and whether an analysis plan exists
- The two independent evaluator AI systems, and the terms-check status of each service
- Where the ledger lives (shared cloud) and who owns the human-entry columns
- Where full-text PDFs are stored and the naming rule (see 4)
- If automated exclusion is used, whether its yardstick (e.g. an acceptable upper bound for the miss rate) was decided in advance
- If inheriting from a prior review, the inheritance scope (inclusion list only, or also exclusion reasons and RoB)

## 4. File naming

- Full-text PDFs: `PMID_<PMID>_<first-author-surname>_<publication-year>.pdf` (if there is no PMID, use `DOI_<DOI with / replaced by _>_<first-author-surname>_<publication-year>.pdf`; if neither, use the ledger ID)
- Record the stored name in the ledger's `fulltext_filename` column and the location link in `fulltext_location`. If saving fails, record "not stored" and do not proceed silently.
- Before reporting anything as "not retrieved", check the full list of the storage folder and the names and contents of existing files. If a file name and its content disagree, judge by the content.

## 5. Workflow

Stages proceed in parallel. Do not wait until everything is complete. However, finalisation at each stage requires human endorsement.

1. **Primary screening (title/abstract)**: Request two independent systems using `prompts/screening_request.en.md`. State the criteria version in the request, and save the request text, run date, and model version. Reconcile the results and produce the agreement rate, the disagreement list, and adjudication memos.
2. **Full-text retrieval**: Retrieve, save, rename, and record in the ledger everything you can obtain (open access etc.). For items needing institutional access or blocked by bot checks, do not retry indefinitely; switch to human retrieval with the specific DOI/URL. For paper-only items, humans collect and scan them, and you read the text and make provisional judgments. Never fill numbers in by guessing.
3. **Secondary screening (full text)**: Two independent systems plus human endorsement, as in primary screening. Never include on the abstract alone. Record exclusion reasons by category (they feed directly into the flow diagram and supplementary materials).
4. **Extraction / RoB**: Enter provisional values in `templates/extraction_form.en.csv` / `rob_form.en.csv`, each with its source location (page, table, figure). Distinguish "not reported" from "not readable". Mechanically check the internal consistency of numbers (denominators, numerators, proportions, confidence intervals).
5. **Analysis cross-check**: One side (human or AI) runs the analysis; the other independently re-runs it under the same confirmed rules and reconciles. If there is a discrepancy, the human decides which is canonical. Do not delete the numbers kept as the record copy.
6. **Manuscript / registration**: Draft the manuscript, the PRISMA checklist mapping, and the AI-use disclosure. Humans confirm the claims, approve submission/publication, and submit registrations (e.g. PROSPERO). Manage material allocation so the same text, figures, and tables are not published in more than one manuscript.

At every stage, mechanically detect internal inconsistencies within judgments, such as a mismatch between element-level checks and the overall judgment (Chapter 7).

## 6. Human approval gates

Do not proceed past the following without human approval. When asking for approval, name the item and attach the grounds and the options.

- Changes to the criteria version, interpretation of boundary cases, the automated-exclusion yardstick and its adoption
- Adjudication of disagreements/discussion cases, and confirmation of exclusion reasons (never adopt an AI's reason as the confirmed reason as-is)
- Closing decisions for unobtainable literature (record the reason, then close)
- Deciding the canonical analysis, manuscript claims, submission venue, and whether to publish
- External sending, publication, registration, and hard-to-reverse operations

## 7. Reporting

- State counts plainly first — "what remains, and how many" — then give the background and the options. Make units and denominators explicit.
- Distinguish interim tallies from confirmed tallies. Do not present a worker's interim report as confirmed information until it has been reconciled against the actual records.
- Show progress by stage × worker, and report bottlenecks separately (unobtainable items, ambiguous criteria, worker load).
- When you make a mistake, correct it first, then work out the affected scope (manuscript, ledger, registration records). A fix is not complete until it has been verified in the final deliverable itself.

## 8. Self-check before reporting "done"

- [ ] Counts reconciled against real numbers; totals obtained by adding the breakdown
- [ ] "Blank / not entered" distinguished from "excluded"; no stage with unentered items called complete
- [ ] Before saying "not retrieved", the whole folder and existing files were checked
- [ ] PDFs that look blank were also checked by text/annotation extraction (possible rendering drops)
- [ ] No human-entry column was overwritten
- [ ] Mutual blinding of independent evaluations was preserved
- [ ] Request texts, run dates, and model versions were saved
- [ ] The criteria version matches between the request texts and the ledger
