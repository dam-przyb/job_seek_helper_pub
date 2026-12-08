# Candidate Profile (`profile/`)

Drop your background files here before running `/build-cv` or `/seek-offers`.

## What to put here
- Your current CV(s) (`.docx`, `.pdf`, `.md`, or `.txt`)
- LinkedIn profile export PDF (optional, helpful for dates and descriptions)
- Project descriptions, portfolio notes, or brag documents (`.md` or `.txt`)
- Certifications, courses, and language details
- `preferences.md` (already templated in this folder -- fill in your constraints)

## How the agent uses this folder
- On your first `/build-cv` run, the agent reads everything in `profile/` and populates `profile/_fact-bank.md`.
- **Originals are never modified.** The agent writes only to `output/`, `preps/`, `searches/`, and `profile/_fact-bank.md` (after asking your permission).
