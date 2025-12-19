# Frogies Arcade — Lite

This is a tiny static prototype that lists game cards and links to official pages. It does not host games (Roblox, Free Fire, etc. are proprietary).

Run locally:

```bash
pip install -r requirements.txt  # optional: for tooling
cd arcade-site
python -m http.server 8000
# then open http://localhost:8000
```

Notes:
- Links point to official sites only.
- If you want embedded players, the developer must verify licensing and embed permissions for each title.

Playability notes:
- For quick browser play, we link to now.gg when available — it runs many mobile games in the browser.
- On desktop, if now.gg exists for a title we open it; otherwise we offer an emulator guide.
- On mobile, the Play button will attempt to open the native app, then fall back to the store or now.gg.

Emulator quick-start (desktop):
1. Download BlueStacks (https://www.bluestacks.com/) or LDPlayer (https://www.ldplayer.net/).
2. Install and sign in to Google Play / App Store inside the emulator.
3. Install the game and run it.

Legal/licensing: embedding or redistributing games may violate publisher terms — always use official channels.

Deployment
---------
- This repository includes a GitHub Actions workflow that publishes `arcade-site/` to GitHub Pages on pushes to `main` (see `.github/workflows/gh-pages.yml`).
- To enable, go to the repo Settings → Pages and choose the `gh-pages` branch (the action will create it) or leave defaults.

Admin
-----
- The Admin UI in the site stores changes in the browser's `localStorage` and provides Export/Import for persisting the catalog.

