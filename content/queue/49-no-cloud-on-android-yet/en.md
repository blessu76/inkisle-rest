---
title: No cloud on Android yet
description: On iOS, Inkisle keeps progress in iCloud. On Android, the same code falls back to the device only, and the leaderboard stays hidden until the shared kit grows an Android path.
slug: no-cloud-on-android-yet
lang: en
category: making-of
keywords: Inkisle, Android, iCloud, leaderboard
image_alt: Two phone outlines, one linked to a cloud and one standing alone, beside an empty scoreboard frame.
copy_review: quill 2026-12-11
---

Inkisle saves progress through one piece of shared code. On iOS that code hands the game a store backed by iCloud, so progress, the language and nickname choices and the free Ink balance follow the same Apple account to another device. On Android the same call returns a store that keeps everything on the phone. We’re developing Inkisle for both iOS and Android.

The leaderboard follows the same pattern. iOS submits scores through Game Center. On Android the code asks for a score sink and gets one that does nothing, and the Play Games app id and board ids are still empty, so the leaderboard screen stays hidden rather than showing a button that cannot work.

This is a deliberate stopping point, not a bug to fix in the app alone. Android can reuse the same save keys and the same merge rules once the shared kit grows an Android path — one option we are reviewing is Google Play Games Saved Games, with the device store as the fallback when nobody is signed in or the phone is offline. That is still under review, not settled, and until then Android progress stays on the device.

## FAQ

### What would it take for Android to carry progress between phones?

The shared kit would need an Android cloud path that keeps the same save keys and merge rules; until then Android keeps progress on the device only.

### Why is the leaderboard missing on Android?

The Play Games app id and board ids are empty, so the code hides the entry instead of showing a dead button.
