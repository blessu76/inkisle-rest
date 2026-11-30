---
title: When a temporary sound file disappears
description: Inkisle now checks its temporary sound files before playback and rebuilds a missing file when a sound needs it.
slug: when-a-temporary-sound-file-disappears
lang: en
category: making-of
keywords: Inkisle, game audio, sound effects, sea ambience, temporary files
image_alt: An arrow leads from a dotted file outline to a solid file icon with a wave inside.
copy_review: iris 2026-11-29
published: 2026-11-30T17:15+09:00
---

Inkisle plays sound effects and sea ambience from temporary WAV files. The game used to remember where it had written a file and reuse that path. If the file disappeared while the game was running, the saved path still pointed to the same place, but the next playback could fail.

We’re developing Inkisle for iOS.

## Look for the file before playing it

Before reusing a path, the game now checks that the file is still there. If the file is missing, it writes it again. The sea ambience makes the same check each time its loop starts another pass. When two requests for the same effect arrive together after a file disappears, they share one rewrite.

## Remove a file on purpose

In tests, we deleted a sound effect file and checked that the next request recreated it and passed it to a test player. We removed the sea ambience file between passes and checked the next pass too. The tests cover file recovery and the requests sent to the player. How often this happens on a phone, and how the recovery sounds there, still need a device check.

## FAQ

### When does the game rewrite a missing sound file?

It writes the file again when an effect needs it or when sea ambience needs it for another pass.

### What did the tests check?

They checked that the file was recreated and that the next request reached the test player.
