# TuxNest UI/UX Preview

A standalone, frontend-only implementation of the ten recovered original UI captures. Includes 14 separate demo routes and six responsive viewport presets. No backend, databases, API keys, real command execution or external integrations.

## Structure

- [`dist/index.html`](dist/index.html): central dashboard with all 14 routes, original filename labels, visual comparisons and responsive previews.
- [`dist/manifest.js`](dist/manifest.js): full route registry.
- [`dist/assets/`](dist/assets/): sanitized reconstructed comparison images.
- [`TuxNest_Visual_Comparison_Report.md`](TuxNest_Visual_Comparison_Report.md): source provenance, measured limitations, interaction coverage and route table.
- [`static-verification.json`](static-verification.json): static asset and syntax verification.
- [`test_ui.py`](test_ui.py): browser test runner for a workstation with Chromium, Python Playwright and Pillow.

## Run locally

From the repository root:

```bash
python3 -m http.server 8080 --directory ui-ux-preview/dist
```

Open the static dashboard at http://localhost:8080/. All routes remain client-side.

## Verification

All 17 HTML files passed local link and JavaScript syntax checks. Fresh browser screenshots and interaction tests have not been independently verified because the available Chromium executable was missing. Original styled pixel parity cannot be measured: the recovered originals omitted external stylesheets. Publicly tracked baselines are reconstructed demo screenshots, not original captures. The six viewport controls are implemented but are not proof of six successful browser test runs.

## Production boundary

This folder remains outside `sites/`. The Desktop-only deployment step mounts `dist/` at `/ui-ux-preview/` and checks every HTML route after publication. Other product sites and their source files are unchanged.
