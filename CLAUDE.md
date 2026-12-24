@AGENTS.md

# CLAUDE.md — Claude-specific notes

Everything in `AGENTS.md` applies here (imported above); this file adds only Claude-specific extras.

- Keep the private kit (`vendor/ipe_web_kit/`) **read-only**. If something looks wrong there, report a suggestion (file · line · reason · proposed change) instead of editing it — kit changes happen in the kit's own repo.
- Write only what you have confirmed against the real files; anything unconfirmed gets an `[unverified]` marker (never in `content/queue/` — the gate rejects it).
