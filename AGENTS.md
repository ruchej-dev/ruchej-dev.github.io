# AGENTS.md — ruchej-dev.github.io (public profile site)

This repository is the **source of the public page <https://ruchej-dev.github.io/>** — the profile
and project showcase of Aleksandr Vinogradov (ruchej). Any agent working in this folder is
maintaining that page, not an app source tree.

- **Published URL:** <https://ruchej-dev.github.io/>
- **GitHub repository:** `ruchej-dev/ruchej-dev.github.io`, branch `main`
- **Pages setup:** legacy static Pages from `main`, repository root; `.nojekyll` is present, so
  Jekyll does not process the site.
- **Entry point:** `index.html` (static HTML, no JS, no build step).
- **Styles:** `assets/site.css` (light/dark via `prefers-color-scheme`, responsive).
- **Machine-readable sources:** `projects.json`.
- **Assets:** `assets/<project-id>/…` (images are copies of files from the source projects; never
  edit a copied image by hand).

Reply to the owner in Russian. The site copy itself is English (app names may be bilingual, e.g.
“Stopokhod / Стопоход”).

## Active projects

`projects.json` is the canonical list of paths, links, version files, info files and image
mappings. At the time of writing the active projects are:

| id | What | Local checkout (relative to this repo) | GitHub | License | Status |
|---|---|---|---|---|---|
| `stopokhod` | Android step tracker and activity diary (Kotlin, Jetpack Compose) | `../stopokhod` | <https://github.com/ruchej-dev/stopokhod> | Stopokhod Non-Commercial 1.1 | shipped |
| `photocat` | local photo-archive cataloguer (Rust, egui) | `../photocat` | <https://github.com/ruchej-dev/photocat> | Apache-2.0 | in development |
| `z3l` | parametric cabinet furniture 3D editor (Rust, wgpu + egui) | `../vibe-pro/z3l` | <https://github.com/ruchej-dev/Z3L> | Z3L Non-Commercial 1.0 | in development |

Older experiments (`eventflow`, `pulse`, `vms-prototype`) are static links in `index.html`; they
are not synced unless the owner reactivates them.

Related pages owned by other repositories — link them, do not edit them from here:

- `https://ruchej-dev.github.io/photocat/` — built from `../photocat/docs/` (Pages source:
  branch `main`, folder `/docs`).
- `https://ruchej-dev.github.io/stopokhod-fdroid/` — built from the separate
  `ruchej-dev/stopokhod-fdroid` repository.

## Where to take fresh information

The **local source checkouts are the primary source of truth**; the public page is only a cached
presentation of their current state. Never update the page from memory or from old copy in this
repo.

For each active project, in this order:

1. Read its entry in `projects.json` for the local path, version file, info files and links.
2. Check the checkout state:
   ```bash
   git -C ../stopokhod status --short && git -C ../stopokhod log -1 --oneline
   git -C ../photocat  status --short && git -C ../photocat  log -1 --oneline
   git -C ../vibe-pro/z3l status --short && git -C ../vibe-pro/z3l log -1 --oneline
   ```
   Do not discard or commit changes in the source projects from this repo.
3. Read the current facts from these files in the project:
   - **Stopokhod** (`../stopokhod`): `version.properties`, `README.md`, `CHANGELOG.md`,
     `docs/PRIVACY.md`, `docs/play/store-listing-ru.md` / `docs/play/store-listing-en.md`. Feature
     facts live in README/screens; store listing gives the short product pitch.
   - **photocat** (`../photocat`): `Cargo.toml` (version), `README.md`, `docs/index.md`,
     `docs/SCREENSHOTS.md`, `CHANGELOG.md`. The project's own page is `docs/index.md`; keep this
     root page as a summary and link `/photocat/` for details.
   - **Z3L** (`../vibe-pro/z3l`): `Cargo.toml` (version), `README.md`, `PROJECT.md`,
     `docs/philosophy.md`, `plan/STATUS.md` (the first `STATE:` line and “Next”; note which
     features are actually built), `CHANGELOG.md`.
4. For any number or claim on the page (file counts, timings, versions, supported formats,
   licenses), verify it against the source project right now. If a fact is not in the sources,
   leave it out or ask the owner.
5. For in-development projects, do not present planned features as shipped. `plan/STATUS.md` and
   README distinguish what works now from what is next.

The site describes the **local current work**, including work not yet released; say “in
development” where appropriate and avoid release dates unless they are in the source.

## Images: sync from the projects

Images are **generated/copied from source project paths**, never hand-drawn here. The mapping lives
in `projects.json`; run:

```bash
python3 tools/sync_assets.py
```

The script prints each source checkout’s version/commit/dirty state, then copies and downsizes
images into `assets/<project-id>/` (JPEG q84, max width from `projects.json`). It fails if a
required source image is missing. `optionalSource` entries (currently the Z3L local kitchen render,
which lives in a gitignored folder) keep the already committed asset if the source file is absent.

Current image sources:

- **Stopokhod**
  - icon + favicon: `../stopokhod/docs/icons/01-warm_512.png` → `assets/stopokhod/icon.png`,
    `assets/favicon.png`
  - 9:16 store screenshots (generated by the Stopokhod store tests and
    `../stopokhod/tools/make_rustore_screenshots.py`) from
    `../stopokhod/docs/play/rustore/ru/`: `01_today.jpg`, `06_route_map.jpg`,
    `04_workout_active.jpg`, `08_widgets.jpg` → `assets/stopokhod/{today,route-map,workout,widgets}.jpg`
  - If UI changed, regenerate those screenshots **in `../stopokhod`** first (record the
    `WorkoutStoreScreenshotTest` / other `rustore_*` tests and run `make_rustore_screenshots.py`),
    then run the sync here.
  - Privacy: `06_route_map.jpg` is rendered from the owner’s real recorded GPS track. Do not replace
    it with more personal tracks or publish new location data without owner confirmation; the
    existing copy is approved for the current page.
- **photocat**
  - icon: `../photocat/assets/photocat-icon-256.png` → `assets/photocat/icon.png`
  - screenshots: `../photocat/docs/screenshots/en/main-grid.jpg`, `search.jpg` →
    `assets/photocat/{main-grid,search}.jpg` (English screenshots for this English page; Russian
    twins live in `docs/screenshots/ru/`).
  - After UI changes, screenshots are retaken in `../photocat` with `bash docs/screenshots.sh`.
- **Z3L**
  - render: `../vibe-pro/z3l/local/scenes/studio-work/kitchen-final-render.png` →
    `assets/z3l/kitchen-render.jpg`. This is a local, gitignored work-in-progress render; check
    with the owner if it is stale before publishing a new one. Z3L’s wordmark is
    `../vibe-pro/z3l/assets/logo.svg` if a raster logo is needed later.

Never commit private keys, tokens, personal data or unrelated local files from the source
projects. Keep images reasonably small: use the existing width limits; do not add multi-megabyte
originals to this repo.

## Updating the page

Typical update (“refresh the page from the projects”):

1. Read the fresh info from all active projects using the list above.
2. If UI/screens changed, regenerate screenshots in the relevant source project first.
3. Run `python3 tools/sync_assets.py`; review `git status`/`git diff` in this repo.
4. Update `index.html` and `README.md`:
   - keep the page short, accurate and in plain English;
   - Stopokhod: current version, shipped features, links; keep the privacy/network wording honest
     (network only for the user-triggered GitHub update check and map tiles when opening a route;
     no accounts/ads/telemetry);
   - photocat: current version, capabilities, stats only if verified, current screenshots and
     links to `/photocat/`, releases and source;
   - Z3L: current version, what works now vs in development, render, source link; license wording
     stays source-available/non-commercial for Z3L;
   - update the `.meta` version numbers when the version files change.
5. Run checks:
   ```bash
   python3 tools/check_site.py
   ```
   The checker verifies local links/images, `alt` text, required section ids and content phrases,
   dark-theme CSS and no extra HTML files. If `chromium` is available, also preview the page:
   ```bash
   chromium --headless --no-sandbox --disable-gpu --hide-scrollbars \
     --screenshot=/tmp/profile-page.png --window-size=1280,2200 index.html
   ```
   Check both desktop and a narrow (~390px) viewport; look for broken images and overflow.
6. Commit and publish from the `main` branch:
   ```bash
   git add -A
   git commit -m "docs: refresh project page"
   git push origin main
   ```
   GitHub Pages deploys automatically (usually <1–2 minutes). Verify live:
   ```bash
   curl -sS -o /tmp/live.html -w '%{http_code}\n' https://ruchej-dev.github.io/
   grep -q "Stopokhod" /tmp/live.html
   ```
   Also check that every referenced local asset returns 200.

Small factual edits (for example bumping a version or adding one link) can be a single commit; larger
redesigns should be separate from content updates. Do not push if `check_site.py` fails.

## Page rules

- Static site only: plain HTML + CSS, no backend, no build step, no JavaScript needed, no external
  fonts/CDNs/trackers. Images are local files under `assets/`.
- Accessible: semantic headings, `alt` on every image, contrast in both light and dark schemes,
  usable on mobile.
- Honest privacy position everywhere: “local-first”, “no ads/accounts/telemetry”; for Stopokhod
  mention the explicit network uses when describing privacy; for photocat mention local processing
  and explicit model download; for Z3L do not call it open source (source-available, non-commercial).
- Keep license notes/links for each project and the “source-available” wording for non-OSI licenses.
- No invented metrics. Copy stats only from the source project and make clear when a number is a
  measured demo/benchmark if the source says so.
- The owner is the only source for personal facts (e.g. Z3L local renders, personal GPS tracks).
  Ask before publishing anything that is not already public in the project repository.

## Adding or removing an active project

1. Add/edit its entry in `projects.json` (local path, repo, page/releases links, license, version
   file, info files, asset mappings).
2. Add a `<article class="card project-card" id="<id>">` block in `index.html` (and a short section
   in `README.md`) with its icon/render, current description, links and status.
3. Update the Active projects table in this file.
4. Add the project id to the required ids in `tools/check_site.py` if it is meant to always be
   present.
5. Run `sync_assets.py` + `check_site.py`, then commit and verify live.

If a project is archived, keep it under “Older experiments” in `index.html`/`README.md` and remove
its active image/assets only when they are no longer referenced.

## Reference

- Site page: <https://ruchej-dev.github.io/>
- Stopokhod source and docs: <https://github.com/ruchej-dev/stopokhod>
- photocat source/page: <https://github.com/ruchej-dev/photocat> ·
  <https://ruchej-dev.github.io/photocat/>
- Stopokhod F-Droid repo: <https://ruchej-dev.github.io/stopokhod-fdroid/>
- Z3L source: <https://github.com/ruchej-dev/Z3L>
