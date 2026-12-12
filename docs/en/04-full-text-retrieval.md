# 4. Full-Text Retrieval (PDF and Paper)

Full-text retrieval is often the rate-limiting stage of a review. The division of labor here determines overall speed.

## PDFs: retrieval, saving, renaming

What the AI can obtain (e.g., open access) is completed on the AI side.

## What humans do

- Retrieve items requiring **institutional access**. If the AI is blocked (e.g., bot walls), do not make it retry endlessly; switch to a division of labor where the human retrieves the file in their own browser and hands it over.
- Place retrieved files in the designated shared-cloud folder; file-name standardization can be left to the AI.
- Report unobtainable items with reasons, for a decision to close them out.

## What the AI does

- Download PDFs and save them to shared cloud storage (e.g., Google Drive).
- **Standardize and correct file names** from bibliographic data (author, year, journal, etc.) so they can be matched against the ledger. This renaming is mundane, but at a scale of hundreds of items it is a large human burden, and delegating it to the AI helps enormously.
- On receipt, record identification (which ledger record it is) and storage location in the ledger. If saving fails, record "not stored" and say so — never proceed silently.
- Search the whole folder listing regardless of file-name format; question the search method itself before reporting "not found."
- Make provisional judgments from the full text (secondary screening, extraction, RoB). These are provisional; finalization requires human endorsement.

## Paper-only literature

Often no PDF is available and items can only be obtained on paper — older literature, domestic journals, book chapters, and the like.

### What humans do

- Collect the paper copies (library, document delivery, interlibrary loan). Only humans can do this.
- **Scan them to PDF and save to the shared cloud**, at a resolution where text is legible, checking for missing pages.

### What the AI does

- **Recognize the scanned images as text (OCR-like reading) and make provisional judgments.** Even without a text layer, reading content from images for secondary screening and extraction proved quite effective in practice.
- Flag uncertain readings (numbers, tables, figures) as uncertain and route them to human checking. Never fill in numbers by guesswork.
- Note that PDF rendering can drop annotations or text; check text/annotation extraction before judging a page "blank."

## Legal positioning

The author's understanding and practice regarding downloading/saving/renaming, and the distinction between full-text evaluation and training use, are summarized in [Chapter 6](06-legal-and-governance.md). These are not definitive legal judgments and presuppose that users verify for themselves.
