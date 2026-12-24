@AGENTS.md

# CLAUDE.md — Claude-specific notes

Everything in `AGENTS.md` applies here (it is imported above). This file adds only what is specific to working as Claude in this repo.

## Workflow

- Before a commit, run `bash scripts/check.sh` and confirm it prints `GREEN`. If it is not green, fix the cause — never work around the gate.
- When changing content or Markdown, run `python3 scripts/build_site.py` and include the regenerated files in the same commit; the gate (step 3) fails on a stale generated tree.
- Read the sources before editing — `content/`, `scripts/`, `tests/`, `docs/`, `ops/` — instead of assuming their contents.
- Keep the private kit (`vendor/ipe_web_kit/`) **read-only**. If you find something to change there, report it as a suggestion (file · line · reason · proposed change) rather than editing it; kit changes are handled in the kit's own repo.

## Honest status (do not drift)

- Inkisle is **in development and not released**. No store link, release date or price may be claimed anywhere.
- Anything not actually verified is marked **[unverified]** (in the post's language); a bracketed `[unverified]` marker is **not** allowed in `content/queue/` files (the gate rejects it).
- Write only what you have confirmed against the real files; mark unconfirmed statements `[unverified]`.

## Safety

- Never read, print or commit secrets (environment files, keys, tokens). The build already refuses common ones.
- Do not write local home paths, personal data or internal tool names into public source text (see `FORBIDDEN` in `scripts/build_site.py`).
