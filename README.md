# inkisle.ipe.rest

Home page and production journal of **Inkisle** (F-019), an island-conquest strategy game by ipe() — *in development, not released*.
Static site on GitHub Pages (`CNAME` = inkisle.ipe.rest). Python 3.8+ standard library only; no build dependencies.

English lives at the root (`/`, `/about/`, `/journal/`, `/journal/<slug>/`); every other language is under `/<lang>/…`
with the same slugs. `hreflang` links all language versions and `x-default` = English.

## Layout

| Path | Role |
|---|---|
| `content/i18n/<lang>.json` | UI strings + home copy, 12 languages (`en` root, `ko` original, 10 AI translations) |
| `content/pages/<lang>/{about,privacy}.md` | about / privacy policy |
| `content/journal/<slug>/<lang>.md` | **published** posts. Front matter incl. `published: YYYY-MM-DDTHH:MM+09:00` |
| `content/queue/NN-<slug>/<lang>.md` | queued posts (no `published:` yet). `NN-` orders the queue |
| `scripts/build_site.py` | generator → `index.html`, `<lang>/…`, `journal/…`, `sitemap.xml`, `robots.txt`, `llms.txt`, `*/feed.xml`, `404.html` (generated, never hand-edit) |
| `scripts/publish_post.py` | queue → journal (stamps the time, refuses future), then build + sitemap check |
| `scripts/check_sitemap.py` | sitemap ↔ files ↔ posts ↔ hreflang consistency (`--live` after deploy) |
| `scripts/indexnow.py` | IndexNow ping (key file `<32 hex>.txt` at the root) — 3-line shim over the web kit |
| `vendor/ipe_web_kit.lock` | pin of the **private** company web kit (F-024): tag, commit, manifest hash. The kit source is not committed (this repo is public): `vendor/ipe_web_kit/` is gitignored and installed by `scripts/kit_lock.py sync` / CI. Build-time only, not deployed |
| `scripts/kit_lock.py` | `check` (installed kit == lock) · `sync --kit <clone>` (install the locked tag) · `sync --kit <clone> --update --tag vX.Y.Z` (move the lock) |
| `scripts/make_art.py`, `render_png.js` | vector art (logo, hero, covers) and the PNGs (OG image, icons) |
| `scripts/check.sh` | **green gate** — run before every commit |
| `docs/TRANSLATION.md` | translation pipeline |
| `ops/` | daily publish automation: random afternoon slot (12:00–17:59 KST, `ops/slot_gate.py`): script + launchd plist (installed by the maintainer, not by the repo) |

Generated and never hand-edited: `index.html`, `<lang>/` (incl. `about/`, `privacy/`, `journal/`, `releases/`),
`journal/`, `about/`, `privacy/`, `releases/`, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt`, `*/feed.xml`.
Everything else (`content/`, `scripts/`, `tests/`, `docs/`, `ops/`, `assets/`, `vendor/`) is a source.
The deploy workflow builds from the sources and ships only the generated tree (see `.github/workflows/deploy.yml`).

## Everyday commands

```
python3 scripts/build_site.py             # rebuild generated files
bash scripts/check.sh                     # sources, tests, "build is up to date", sitemap — must print GREEN
python3 scripts/publish_post.py --dry-run # what the next publish would do
python3 scripts/publish_post.py           # publish the head of the queue now (then commit + push)
python3 scripts/check_sitemap.py --live   # after deploy: every URL is HTTP 200
python3 scripts/indexnow.py <URL> ...     # after deploy: tell Bing/Naver/Yandex
```

### Local preview

The site is plain static files; the generated tree is already in the repo root, so any static server works:

```
python3 -m http.server 8000    # then open http://localhost:8000/
```

Browse `/`, `/ko/`, `/journal/`, a post and `/about/` at 375 / 320 / 768 / 1280 px before shipping UI changes
(`tests/ui_check.js`, Playwright, enforces no horizontal overflow and no console errors).

### ipe_web_kit (private) — local setup

The kit source is not in this repo (it is public); only `vendor/ipe_web_kit.lock` is. Install the locked tag once per clone (and after a lock change):

```sh
python3 scripts/kit_lock.py sync --kit ~/Developer/ipe_web_kit   # into vendor/ipe_web_kit/ (gitignored)
python3 scripts/kit_lock.py check                                  # installed == lock; scripts/check.sh runs this first
```

CI (`.github/actions/ipe-web-kit`) checks the kit out at the locked commit with a read-only deploy key (secret `IPE_WEB_KIT_DEPLOY_KEY`) and runs the same `sync`.
The launchd publish clone needs the kit installed too, because `scripts/check.sh` is its green gate.

## Deploy (GitHub Pages)

`.github/workflows/deploy.yml` runs on every push to `main` (and on `workflow_dispatch`):

1. **check** — checkout → install the private kit via `.github/actions/ipe-web-kit` (deploy key) → `bash scripts/check.sh` (green gate).
2. **assemble** — `rsync` the repo root minus build-only paths (`content/`, `scripts/`, `tests/`, `docs/`, `ops/`, `vendor/`, `*.md`, `community.json`, `.github/`) into the Pages artifact. The private kit source is never committed and never shipped.
3. **deploy** — `actions/deploy-pages` (with one retry). Live at https://inkisle.ipe.rest (English root) and `/<lang>/…`.

A failed green gate blocks the deploy — the site only ever reflects a state where `scripts/check.sh` printed `GREEN`.

## Rules this site follows (company policy: REACH_PROCESS, ADR 0085)

- One journal post a day while the app is unreleased; the recorded time is the real publish time, never in the future.
- Honest status: Inkisle is *not released*; no store link, date or price is promised anywhere. Unchecked things are marked **[unverified]**.
- SEO/GEO: hreflang (12 + x-default), JSON-LD (WebSite, VideoGame, Blog, BlogPosting, BreadcrumbList), sitemap, robots (AI crawlers allowed), llms.txt, RSS, IndexNow.
- No secrets, local paths or internal tool names in public text (the build refuses them).
- After changing `assets/inkisle.css` or `inkisle.js`, bump `ASSET_V` in `scripts/build_site.py` (cache busting `?v=`) and rebuild.
- Before deploying UI changes: check 375 / 320 / 768 / 1280 px for horizontal overflow (see `tests/ui_check.js`).

See `AGENTS.md` for the agent-facing structure, build/check commands and the 12-language rules.
