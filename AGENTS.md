# AGENTS.md — inkisle-rest (canonical guide for Codex, Claude and other agents)

This is the **public** repository for **inkisle.ipe.rest**, the home page and production journal of **Inkisle** (F-019),
an island-conquest strategy game by ipe(). The static site is built from Markdown and JSON with **Python 3.8+**
and the **pinned private web kit**, then deployed to **GitHub Pages**. The game is *in development and not released*.

`CLAUDE.md` starts with `@AGENTS.md`, so everything here applies to Claude too. Put only Claude-specific extras in `CLAUDE.md`.

## Golden rules

1. **Only edit sources.** `index.html`, `<lang>/`, `journal/`, `about/`, `privacy/`, `terms/`, `releases/`, `404.html`,
   `sitemap.xml`, `robots.txt`, `llms.txt` and `*/feed.xml` are **generated**. Never hand-edit them; run the build instead.
2. **Run the green gate before every commit:** `bash scripts/check.sh` → must print `GREEN`. Fix, do not skip.
3. **Keep the site honest.** Inkisle is *not released*; never promise a store link, date or price. Mark anything unverified
   **[unverified]** in the target language.
4. **No secrets, local paths or internal tool names** in any source text. `scripts/build_site.py` holds a `FORBIDDEN`
   list — local home paths, internal tool names and key/credential markers — that the build refuses; read it there rather
   than copying those strings around. Public text never carries API keys, tokens or environment-file values.
5. **The private kit is read-only here.** `vendor/ipe_web_kit/` (installed from `vendor/ipe_web_kit.lock`, gitignored) is the
   company web kit (F-024). Do not edit it and do not commit its source — this repo is public. Kit changes happen elsewhere.

## Layout

| Path | Role |
|---|---|
| `content/i18n/<lang>.json` | UI strings + home copy. **Identical keys in all 12 languages** — the exact key set is `KEYS` in `scripts/build_site.py` (not `en.json`); the build lists missing/extra keys per language. |
| `content/pages/<lang>/{about,privacy,terms}.md` | about / privacy policy / terms of use (every built language needs all three, `PAGE_SLUGS`). Placeholders `{{OPERATOR}}` `{{EMAIL}}` `{{EFFECTIVE}}`; terms use `{{TERMS_EFFECTIVE}}` (own date, `TERMS_EFFECTIVE` / `TERMS_UPDATED` in `scripts/build_site.py`). |
| `content/journal/<slug>/<lang>.md` | **published** posts (front matter + Markdown). |
| `content/queue/NN-<slug>/<lang>.md` | queued posts, no `published:` yet. `NN-` orders the queue. |
| `scripts/build_site.py` | **generator** (`--check`, `--require-all`, `--root DIR`). |
| `scripts/publish_post.py` | queue → journal, stamps `published:`, then build + sitemap check. |
| `scripts/check_sitemap.py` | sitemap ↔ files ↔ posts ↔ hreflang (`--live` after deploy). |
| `scripts/indexnow.py` | IndexNow ping (thin shim over the kit). |
| `scripts/kit_lock.py` | `check` / `sync --kit <clone>` [+ `--update --tag vX.Y.Z`]. |
| `scripts/check.sh` | **green gate** (kit, sources, queue markers, unit tests, build freshness, sitemap). |
| `scripts/make_art.py`, `scripts/render_png.js` | vector art + PNGs (OG image, icons). |
| `tests/` | `unittest` suite (`test_*.py`) + `ui_check.js` (Playwright, manual). |
| `docs/TRANSLATION.md` | the translation pipeline. |
| `ops/` | daily publish automation (launchd; **not** installed by the repo). See `ops/README.md`. |
| `assets/` | `inkisle.css`, `inkisle.js`, `ipe-lang.js`, `ipe-community.*`, logo/hero/icon/OG art, `posts/` covers. |
| `community.json` | comments/likes config for the kit's `community` module (`enabled: false` = feature off). |
| `vendor/ipe_web_kit.lock` | kit pin (tag + commit + manifest hash). The kit source is **not** committed. |

Sources vs generated — the split the deploy enforces: `content/`, `scripts/`, `tests/`, `docs/`, `ops/`, `vendor/`,
`*.md`, `community.json`, `.github/` are **build-only** and never shipped; everything else is the published tree.

## Commands — build & check

```sh
python3 scripts/build_site.py             # regenerate the site into the repo root
python3 scripts/build_site.py --check     # validate sources only, write nothing
python3 scripts/build_site.py --require-all   # also fail if any of the 12 languages is missing/incomplete
bash scripts/check.sh                     # GREEN gate — run before every commit
bash scripts/check.sh --all-langs         # green gate + --require-all
python3 -m unittest discover -s tests -q  # unit tests only
python3 scripts/check_sitemap.py          # offline sitemap/hreflang consistency
python3 scripts/check_sitemap.py --live   # + every URL answers HTTP 200 (after deploy)
```

`check.sh` steps: (0) kit matches the lock → (1) `build_site.py --check` → (1b) no bracketed **[unverified]** marker in
`content/queue/` in any of the 12 languages → (2) unit tests → (3) rebuild into a temp copy and diff (the committed
generated tree must be up to date) → (4) sitemap check. It prints `GREEN` on success. Run it after **every** source change
(especially after editing Markdown or bumping `ASSET_V`).

Local preview: the generated tree is in the repo root, so `python3 -m http.server 8000` and open `/`, `/ko/`, `/journal/`.
Before shipping UI changes, check 375 / 320 / 768 / 1280 px for horizontal overflow and console errors (`tests/ui_check.js`).

## Deploy

`.github/workflows/deploy.yml` runs on every push to `main` (and `workflow_dispatch`): **check** — install the private kit
via `.github/actions/ipe-web-kit`, then `bash scripts/check.sh` (a failed gate blocks the deploy) → **assemble** — `rsync`
the repo root minus build-only paths into the Pages artifact → **deploy** — `actions/deploy-pages` (one retry). Live at
`CNAME` = `inkisle.ipe.rest` (`/` English, `/<lang>/…`). Cache busting: bump `ASSET_V` in `scripts/build_site.py` when
`assets/inkisle.css`/`inkisle.js` change (`?v=`). After deploy: `python3 scripts/check_sitemap.py --live` and
`python3 scripts/indexnow.py <URL> ...`. Before deploying UI changes, confirm `check.sh` is GREEN and 375 / 320 px have no
horizontal overflow.

### ipe_web_kit (private) — setup

If `scripts/kit_lock.py check` fails, install the locked tag from a local clone (`$KIT_CLONE` is an example variable for the local kit clone path):

```sh
python3 scripts/kit_lock.py sync --kit "$KIT_CLONE"
python3 scripts/kit_lock.py check
```

CI does the same via `.github/actions/ipe-web-kit` with the `IPE_WEB_KIT_DEPLOY_KEY` secret. Bump the lock only with
`python3 scripts/kit_lock.py sync --kit "$KIT_CLONE" --update --tag vX.Y.Z`, then run `check.sh` and commit the lock.

## The 12 languages

`en ko ja zh-Hant es pt-BR fr de id th vi tr` — this exact list and order come from the kit (`ipe_web_kit/languages.py`,
`SUPPORTED`); the site never hard-codes it. `en` = root (`/`), every other language under `/<lang>/…` with the same slugs.
`hreflang` lists all versions + `x-default` = English. `en` and `ko` are **human originals** (`MAIN_LANGS`); the other ten are
**AI translations of the English original** — their front matter must carry `translation_of: en` (or `ko`) and the site shows
an "AI translated" notice linking to the original. Ended languages (`zh` legacy, `ru`, plus `ar`, `hi`) may still sit on disk;
they are **skipped silently and never built** (see `retired()` / `kl.ENDED`). Full rules: `docs/TRANSLATION.md`.

## Post front matter

Required in **every** language file: `title`, `description`, `slug`, `lang`, `category`, `published`
(queue files must **not** have `published:` — `publish_post.py` stamps it). Also used: `keywords`, `image_alt`,
`translation_of` (non-`en`/`ko` files), optional `copy_review` (reviewer tag, informational).
`slug` must match the folder name and `SLUG_RE` (`^[a-z0-9]+(?:-[a-z0-9]+)*$`); `lang` must match the file name.
`published` is ISO `YYYY-MM-DDTHH:MM+09:00` (KST), must be identical across a post's languages and **never in the future**.
Both `en` and `ko` originals must exist for a post (journal and queue).

## The journal queue and daily publish

- One post a day while the app is unreleased. New posts go in `content/queue/NN-<slug>/` with **all 12 languages**
  (`NN` sets the order). `docs/TRANSLATION.md` covers the translation flow.
- `python3 scripts/publish_post.py --dry-run` shows what the next publish would do; `python3 scripts/publish_post.py`
  moves the head of the queue to `content/journal/`, stamps the real KST time, rebuilds and checks the sitemap
  (it never commits/pushes/deploys — that is the caller's job). Missing translations only **warn**; add them later and rebuild.
- The maintainer installs a launchd job that checks the gate every 15 minutes from 12:00 through 18:45 KST.
  The gate draws one daily slot from 12:00 to 17:29 KST, excluding the previous slot's hour. Publishing can start
  at the first eligible check at or after the slot and retry before 18:00 KST. The job uses a dedicated publish clone
  on `main` and runs `bash scripts/check.sh` as its
  gate. If a step fails during publication before the commit is created, the script attempts to restore the working tree.
  If the push fails, it keeps the local commit and retries the push first on the next run. See `ops/README.md`.

## Pitfalls

- Editing generated files by hand — the build overwrites them and `check.sh` step 3 fails. Edit sources, then rebuild.
- Forgetting to rebuild (and re-commit the generated tree) after a Markdown/content change — `check.sh` step 3 catches it.
- Changing `assets/inkisle.css` or `inkisle.js` **without** bumping `ASSET_V` in `scripts/build_site.py` (`?v=` cache busting).
- Adding/removing an i18n key in one language only — every `content/i18n/<lang>.json` must carry exactly the `KEYS` set from `scripts/build_site.py`.
- Promising a release date/price/store link, or leaving an unmarked unchecked claim — see the honesty rules above.
- Adding a bracketed `[unverified]` marker to a **queue** file — `check.sh` step 1b rejects it in all 12 languages
  (published journal posts may still carry it).
- Reusing a slug that already has a `content/journal/` folder — the queue rejects it (`slug already used`).
- A `published:` line in a queue file, or a differing `published:` across a post's languages.
- Committing the private kit (`vendor/ipe_web_kit/` is gitignored; only the lock is committed).
- Writing local paths, secrets or internal tool names into any source — the build refuses them (see `FORBIDDEN`).

## Don't

Collected from the golden rules and pitfalls above — the things an agent must **never** do here:

- **Don't hand-edit generated files.** `index.html`, `<lang>/`, `journal/`, `about/`, `privacy/`, `terms/`, `releases/`, `404.html`,
  `sitemap.xml`, `robots.txt`, `llms.txt` and `*/feed.xml` are built — edit sources and rebuild.
- **Don't edit or commit the private kit.** `vendor/ipe_web_kit/` is read-only in this public repo and gitignored; never
  commit its source, only `vendor/ipe_web_kit.lock`. Kit changes happen elsewhere.
- **Don't commit secrets, local paths or internal tool names.** `scripts/build_site.py`'s `FORBIDDEN` list refuses them —
  never write API keys, tokens or `.env` values into any source.
- **Don't force-push or rewrite published history.** Publishing pushes to `main` and deploys; never `--force`.
- **Don't publish by hand outside the flow.** New posts go through `content/queue/NN-<slug>/` → `scripts/publish_post.py`
  (queue → journal, real KST stamp); don't skip the queue, hand-write a `published:` time, or bypass `check.sh`/the daily
  `ops/` run.
- **Don't promise a release.** Inkisle is *not released* — no store link, date or price, and no unmarked unchecked claim.
- **Don't change an i18n key in one language only.** Every `content/i18n/<lang>.json` must carry exactly the `KEYS` set
  from `scripts/build_site.py`.
- **Don't slip on the small gates.** No `[unverified]` marker in a `content/queue/` file; no `published:` in a queue file;
  no slug already used by a `content/journal/` folder; no edit to `assets/inkisle.css`/`inkisle.js` without bumping
  `ASSET_V` (`?v=`); don't commit the private kit.

## Definition of done

- `bash scripts/check.sh` prints `GREEN` (run after every source change; fix, don't skip). If a change touched UI, also
  check 375 / 320 / 768 / 1280 px for horizontal overflow and console errors.
- `git diff --stat` shows **no deleted files** and no unintended/generated drift (the committed generated tree matches a
  fresh build — `check.sh` step 3).
- Docs are updated to match the change (README / this file / `docs/TRANSLATION.md`) when behaviour, commands or rules move.
- For a new draft, keep all 12 language files in `content/queue/NN-<slug>/` without a `published:` field.
  Verify all 12 files before handoff. The publisher requires English and Korean and warns about missing translations.
- After publication, verify the stamped files in `content/journal/<slug>/` and confirm that the sitemap check passes.
  Rebuild after UI changes and bump `ASSET_V` when the site CSS or JavaScript changes.

## Commit trailers

If your workflow requires commit trailers, substitute the appropriate values for the placeholders below.

```
git commit -m "<summary>" --trailer "Room: <room-id> <room>" --trailer "Room-Task: <one line>"
```
