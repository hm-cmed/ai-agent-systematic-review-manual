# 1. Operational Model and Roles

## The idea

The value of a resident AI agent lies not in single-step accuracy, but in being the **operational lead across all stages**: ledger management, literature retrieval, cross-checking judgments, amending registrations, and drafting manuscripts and figures, all while retaining context. Humans concentrate on judgment and responsibility.

Most existing research on AI in reviews is "one review × one step (title/abstract screening) × accuracy." This manual covers "multiple reviews × all stages × operations and governance."

## Roles

| Role | Who | Responsibility |
|---|---|---|
| PI | Human | Final decisions, adjudication, eligibility criteria, approval to submit/publish |
| Operational lead | Resident AI agent | Single point of ledger updates, progress tracking, cross-checking, tidying, records, drafting |
| Independent AI assessors | Multiple AI services/models | Provisional judgments for screening, extraction, RoB (blinded to each other) |
| Human reviewers | Collaborators | Endorsement/correction, consensus, expert judgment |

## Five governance rules

1. **Ledger updates are centralized in the operational lead; human input is never overwritten.** Human judgments and corrections live in dedicated columns that the AI only reads.
2. **AI assessments are independent and mutually blinded.** If independence collapses, agreement rates and double-checking lose meaning.
3. **Eligibility criteria are versioned; changes are recorded as decisions** — when, by whom, and why. When an interpretation is clarified mid-course, revisit records decided under the old interpretation.
4. **Interim reports are not conveyed as final until verified against the actual files.** Separate interim cross-checks from completion.
5. **Do not use service tiers whose terms allow inputs to be used for training or improvement.** Choose paid tiers that exclude such use (see [Chapter 6](06-legal-and-governance.md)).

## What humans do

- Define the question, eligibility criteria, and analysis plan; approve criterion changes with reasons.
- Endorse or correct AI provisional judgments; resolve disagreements by consensus/adjudication.
- Retrieve literature requiring institutional access and collect paper-only items (Chapter 4).
- Make final decisions on claims, target journal, and publication; check the AI-use disclosure.
- Receive progress reports and intervene where work is stalled.

## What the AI does

- Create and update the ledger; deduplicate; aggregate counts and check consistency.
- Draft requests to independent AI assessors, collect results, and build cross-check tables.
- Retrieve, save, and rename full-text PDFs; visualize progress; detect and report stalls.
- Maintain the methods record (who decided what, when); draft registration amendments (e.g., PROSPERO).
- Draft manuscripts, figures, and supplements — without finalizing claims.

## Records

- **Three-column endorsement record**: human check (endorse/correct), date, and correction details as ledger columns.
- **Methods record file**: version history of criteria, decisions, deviations and their reasons, in chronological order.
- **Saved requests**: prompts/instructions to AI services, with execution dates and model versions, for reproducibility.
