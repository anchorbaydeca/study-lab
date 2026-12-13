# Role-play packet generator (Anchor Bay Method format)

Builds the 9-page student packet and 4-page judge packet used for every case in `data/roleplays.json`.

- **Student packet:** read-first Anchor Bay Method page, the case, the situation with notes, the worksheet, the pyramid, D-E-C-A evidence (2 pages), the script outline, and the partner checklist.
- **Judge packet:** instructions with the two required questions, what to look for, how to score, and the evaluation form on the 2026–27 rubric.
  - Principles and PFL events: 4 PIs × 12 points.
  - Individual Series and TDM events: 5 PIs × 10 points.

## Files
- `cases.py`: chapter-written Case 2s (11 events) plus the student-packet data for the Northwood BSM and HRM cases.
- `case1_pis.py`: official 2026–27 PI wording and judge look-fors for each Case 1.
- `gen.py`: builds the HTML. Import `run(cases)`, or run `python3 gen.py [CODE ...]`.
- `pdf.js`: prints `build/*.html` to Letter PDFs with Playwright and reports any page that runs into the footer.
- `case1.py`: rebuilds the Case 1 packets from `data/roleplays.json`.
- `merge.py`: one-time merge of the Case 2s and the Northwood cases into `data/roleplays.json` (Dec 9, 2026).

## Before running
1. Copy `assets/abhs-deca-horizontal-red.png` to `tools/packets/build/logo.png`.
2. Put `Gotham-Bold.ttf` in `tools/packets/build/`. It is licensed, so it is not in this repo. Without it, headings fall back to Arial.

## Rules
- Every case uses **official DECA performance indicator wording**, taken from the 2026–27 cluster PI lists, never paraphrased.
- Each case stays within the event's District instructional area.
- No student names and no MBA Research references go in student-facing PDFs.
