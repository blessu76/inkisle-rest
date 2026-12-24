# inkisle.ipe.rest

Home page and production journal of **Inkisle** (F-019), an island-conquest strategy game by ipe() — *in development, not released*.
Static site on GitHub Pages (`CNAME` = inkisle.ipe.rest). Building requires Python 3.8+ and the pinned private web kit.

English lives at the root (`/`, `/about/`, `/journal/`, `/journal/<slug>/`); every other language is under `/<lang>/…`
with the same slugs. `hreflang` links all language versions and `x-default` = English.

## Overview

This repository is the **home page and production journal** of **Inkisle** (F-019), an island-conquest strategy game by
ipe(). It is a **public, static site** served from GitHub Pages at `inkisle.ipe.rest`: a landing page that introduces the
game, an `about` page, privacy policy and terms of use per language, and a **journal** with one post a day in **12 languages**
(`en ko ja zh-Hant es pt-BR fr de id th vi tr`).

What it is **not**:

- **Not the game.** No game code, engine or build lives here — only the marketing page and the journal. Inkisle is
  *in development and not released*, so the site never promises a store link, date or price. Unchecked claims are marked
  **[unverified]** in the target language.
- **Not the app/backend.** There is no server, database or API — only pre-generated HTML/CSS/JS artefacts. The private
  company web kit (F-024, `vendor/ipe_web_kit/`) is a build-time dependency and is never shipped or committed here.
- **Not a hand-edited site.** `index.html`, `<lang>/`, `journal/`, `about/`, `privacy/`, `terms/`, `releases/` and the sitemap/feed
  files are **generated** from `content/` + `scripts/`; edits belong in the sources only (see Layout below).

## Layout

| Path | Role |
|---|---|
| `content/i18n/<lang>.json` | UI strings + home copy, 12 languages (`en` root, `ko` original, 10 AI translations) |
| `content/pages/<lang>/{about,privacy,terms}.md` | about / privacy policy / terms of use |
| `content/journal/<slug>/<lang>.md` | **published** posts. Front matter incl. `published: YYYY-MM-DDTHH:MM+09:00` |
| `content/queue/NN-<slug>/<lang>.md` | queued posts (no `published:` yet). `NN-` orders the queue |
| `scripts/build_site.py` | generator → `index.html`, `<lang>/…`, `journal/…`, `sitemap.xml`, `robots.txt`, `llms.txt`, `*/feed.xml`, `404.html` (generated, never hand-edit) |
| `scripts/publish_post.py` | queue → journal (stamps the time, refuses future), then build + sitemap check |
| `scripts/check_sitemap.py` | sitemap ↔ files ↔ posts ↔ hreflang consistency (`--live` after deploy) |
| `scripts/indexnow.py` | IndexNow ping (key file `<32 hex>.txt` at the root) — 3-line shim over the web kit |
| `vendor/ipe_web_kit.lock` | pin of the **private** company web kit (F-024): tag, commit, manifest hash. The kit source is not committed (this repo is public): `vendor/ipe_web_kit/` is gitignored and installed by `scripts/kit_lock.py sync` / CI. Build-time only, not deployed |
| `scripts/kit_lock.py` | `check` (installed kit == lock) · `sync --kit <clone>` (install the locked tag) · `sync --kit <clone> --update --tag vX.Y.Z` (move the lock) |
| `scripts/make_art.py`, `scripts/render_png.js` | vector art (logo, hero, covers) and the PNGs (OG image, icons) |
| `scripts/check.sh` | **green gate** — run before every commit |
| `docs/TRANSLATION.md` | translation pipeline |
| `ops/` | Daily publishing. The maintainer installs the launchd job. The gate draws one slot per day from 12:00 to 17:29 KST and allows runs from that slot until the 18:00 cutoff. |

Generated and never hand-edited: `index.html`, `<lang>/` (incl. `about/`, `privacy/`, `terms/`, `journal/`, `releases/`),
`journal/`, `about/`, `privacy/`, `terms/`, `releases/`, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt`, `*/feed.xml`.
Everything else (`content/`, `scripts/`, `tests/`, `docs/`, `ops/`, `assets/`, `vendor/`) is a source.
The deploy workflow builds from the sources and ships only the generated tree (see `.github/workflows/deploy.yml`).

## Quick start — everyday commands

To build or run checks, install the pinned private web kit first. Follow the local setup instructions below.
Then run the following commands from the repository root. The green gate also requires Bash and rsync.

```
python3 scripts/build_site.py             # rebuild generated files (after any source change)
bash scripts/check.sh                     # green gate: kit, sources, tests, build freshness, sitemap — must print GREEN
python3 scripts/check_sitemap.py          # offline sitemap ↔ files ↔ posts ↔ hreflang check
```

Working on the journal or shipping a change:

```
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

The kit source is not in this repo (it is public); only `vendor/ipe_web_kit.lock` is. Install the locked tag once per clone (and after a lock change). `$KIT_CLONE` is an example variable for the local kit clone path:

```sh
python3 scripts/kit_lock.py sync --kit "$KIT_CLONE"   # into vendor/ipe_web_kit/ (gitignored)
python3 scripts/kit_lock.py check                     # installed == lock; scripts/check.sh runs this first
```

CI (`.github/actions/ipe-web-kit`) checks the kit out at the locked commit with a read-only deploy key (secret `IPE_WEB_KIT_DEPLOY_KEY`) and runs the same `sync`.
The launchd publish clone needs the kit installed too, because `scripts/check.sh` is its green gate.

## Architecture

The site is built in one direction — **sources → a Python generator → a committed static tree → GitHub Pages**. There is
no runtime, no framework and no bundler; the generator is `scripts/build_site.py`.

- **Sources** — `content/` (Markdown pages, per-language UI strings, journal posts), `scripts/`, `tests/`, `docs/`,
  `ops/`, `assets/` (CSS/JS/art), `community.json`, `vendor/ipe_web_kit.lock`, `.github/`.
- **Generator** — `python3 scripts/build_site.py` renders `content/` + templates + the kit into `index.html`, `<lang>/…`,
  `journal/…`, `about/`, `privacy/`, `terms/`, `releases/`, `404.html`, `sitemap.xml`, `robots.txt`, `llms.txt` and `*/feed.xml`.
  Edit the sources and rebuild. Use `--check` to validate without writing. The `--root DIR` option reads sources from
  DIR and replaces generated files there. For an isolated build, use a complete working copy. The `--require-all`
  option requires all 12 languages for site content and published posts. Check queued translations separately.
- **The private kit (F-024)** — `vendor/ipe_web_kit/` is gitignored and installed from the version pinned in
  `vendor/ipe_web_kit.lock` using `scripts/kit_lock.py sync`. The kit provides languages, language switching, community
  and theme helpers. The site defines its GA4 snippet in `scripts/build_site.py`.
  It is **pinned**: `scripts/kit_lock.py check` verifies the installed kit matches the lock (tag + commit + manifest hash)
  and is the first step of `check.sh`. It is a build-time dependency, read-only in this repo, and never shipped.
- **i18n** — the language list comes from the kit (`SUPPORTED`: `en ko ja zh-Hant es pt-BR fr de id th vi tr`), never
  hard-coded. Every `content/i18n/<lang>.json` must carry the **exact `KEYS` set** defined in `scripts/build_site.py`
  (`en` is the root, `ko` is a human original, the other ten are AI translations of the English original). Changing a
  key in one language only is caught by the build.
- **Journal queue and the daily publish** — new posts go in `content/queue/NN-<slug>/` (no `published:` yet); the head of
  the queue is moved to `content/journal/` and stamped with the real KST time by `scripts/publish_post.py`. In production
  the maintainer installs a launchd job (`ops/rest.ipe.inkisle-publish.plist.template`) that checks the gate every
  15 minutes from 12:00 through 18:45 KST. Each day, `ops/slot_gate.py` draws one slot from 12:00 to 17:29 KST,
  excluding the previous slot's hour. At eligible checks from that slot until just before 18:00 KST, the gate runs
  `ops/publish_daily.sh` in a dedicated publish clone on `main`.
- **Build & deploy** — `.github/workflows/deploy.yml` runs on every push to `main` (and `workflow_dispatch`): install the
  private kit via `.github/actions/ipe-web-kit`, run `bash scripts/check.sh` as the gate, `rsync` the generated tree into
  the Pages artifact, then `actions/deploy-pages`.

## Tests & quality

`bash scripts/check.sh` is the **green gate** — it runs the whole quality chain and prints `GREEN`
on success, failing on the first problem:

- **0/4** — `python3 scripts/kit_lock.py check`: the installed kit matches `vendor/ipe_web_kit.lock`.
- **1/4** — `python3 scripts/build_site.py --check`: source validation (front matter, i18n keys, forbidden strings);
  `--all-langs` adds `--require-all` for the 12 languages.
- **1b/4** — refuses a bracketed `[unverified]` marker in any `content/queue/` file.
- **2/4** — `python3 -m unittest discover -s tests -q`: the unit suite in `tests/` (`test_*.py`).
- **3/4** — rebuilds into a temp copy and diffs it against the committed tree: the generated files must be up to date.
- **4/4** — `python3 scripts/check_sitemap.py`: sitemap ↔ files ↔ posts ↔ hreflang consistency.

`tests/ui_check.js` is a separate **Playwright** script, not part of `check.sh`. When you change a screen, verify by hand
before shipping (and before trusting a deploy): open `/`, a post and `/about/` at **375 px and 320 px** (and 768 / 1280)
for no horizontal overflow and no console errors, and — after changing `assets/inkisle.css` or `assets/inkisle.js` — bump
`ASSET_V` in `scripts/build_site.py` so the `?v=` cache-busting query changes, then rebuild.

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

## For AI agents

Two files carry the instructions for automated contributors — read them before changing anything:

- **[`AGENTS.md`](AGENTS.md)** — the **canonical** guide for Codex, Claude and any other agent: golden rules, layout,
  build/check commands, the 12-language rules, front matter and the journal/daily-publish flow. This applies to every agent.
- **[`CLAUDE.md`](CLAUDE.md)** — Claude Code-specific notes only; it begins with `@AGENTS.md`, so it pulls in the canonical
  guide rather than duplicating it.
