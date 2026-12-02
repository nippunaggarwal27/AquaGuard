# AquaGuard | Milestone III
Bennett University — Technology and Sustainability (2026CSAE102) — Team AquaSense.

## Run the software MVP
1. Extract the ZIP. Open the `app` folder in VS Code.
2. Start a local server from that folder: `python3 -m http.server 8000` (macOS/Linux) or `py -m http.server 8000` (Windows). Open http://localhost:8000 in a normal browser. A direct double-click of `index.html` may work, but browser localStorage behavior for file URLs varies.
3. Click Normal, Caution, Warning, Critical, Rising TDS. Select each metric, filter history, acknowledge an alert and export CSV. Try Well B and manual input. Stop the auto simulator before changing data source. Reload and confirm records persist; export and inspect the file. Clear selected data when desired.
4. To run unit tests: install Node.js if needed, then run `node test.js` inside `app`. No npm dependencies.

## Scope and evidence
Software prototype with simulated and manual/unverified readings, not a connected sensor deployment. Demo thresholds are not water-safety standards. No measured health or environmental impact. Browser checks used an offline in-memory localStorage stub because navigation was restricted in the test environment; real localStorage reload and download click still need local verification. CSV generation itself was checked. All screenshots are actual offline UI captures. `evidence/` contains logs and the seven-row synthetic dataset. `previous_milestones/` contains the supplied files. `documents/` contains editable and PDF deliverables; `media/` contains reel versions. AI-assisted code and drafts require team review and adaptation, per guideline section 6.

## Publish
Upload the complete folder to Drive or GitHub; verify faculty access in a private window. For GitHub Pages, use the app files at the repository root (or rename app to docs and select /docs). Do not publish actual sensitive location data. The official SharePoint templates were not accessible, so the report follows guideline section 11 instead; transfer content into the official templates if required. The original guideline deadline was 1 December 2026; check LMS or request permission if late.
