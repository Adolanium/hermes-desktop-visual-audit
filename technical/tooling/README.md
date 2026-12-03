# Audit tooling (copied for reproducibility)

Scripts used to drive and measure the running app and to build this folder. None of them modify the app.

- `cdp.py`: CDP client (screenshots, evaluate, mouse/keyboard input, window.resizeTo, `cap NAME` capture + measure)
- `audit.js`: in-page detectors (overflow, truncation, target size, accessible name, contrast, tiny text)
- `logger.py`: console/network logger → technical/console-log.jsonl
- `matrix.py`: viewport matrix runner · `encode.py`: frame → H.264 video · `img.py` / `sheet.py`: annotation helpers
- `issues.py` / `data.py`: issue and inventory data · `images.py`: annotated, close-up and original copies · `docs.py`: markdown + index.html · `dashboard.html`: template · `dashcheck.py`: headless dashboard verification
- Screenshots in ../dashboard-verification/ come from an isolated headless Chrome rendering index.html (desktop dark 1440px; phone light 390px).
