---
title: Eleven overlays, one sheet
description: Inkisle had eleven different panels drawn over the game. We replaced them with one sheet that never rises past 60 percent of the screen.
slug: eleven-overlays-one-sheet
lang: en
category: making-of
keywords: Inkisle, panels, mobile layout, interface
image_alt: A paper sheet rising to just over half of a phone screen, pushing the island board behind it.
copy_review: quill 2026-12-08
---

Over the course of development, Inkisle grew eleven different panels that open on top of the game: the settings, the language picker, the release notes, the store, the supporter card, the harbor, the stage card, the sea intro, the nickname prompt, the skip offer and the result sheet. Each had been built on its own, so their heights, corners and close buttons drifted apart. We rewrote them onto one shared panel and gave it a single rule: it never covers more than 60 percent of the screen. We’re developing Inkisle for iOS.

The shared panel keeps a small handle at the top, a close button in the top corner and its own inner scroll, and it no longer puts a "close" button at the bottom. The primary button that a panel really needs — Set sail, Start, the nickname confirm — sits in a fixed footer below the scroll, so it stays within reach even when the body is long.

Two screens deliberately stay outside that rule. The ending is a full-screen page, not a panel, and the result sheet makes you choose again or next, so it keeps no close button.

## FAQ

### How tall does a panel get?

No more than 60 percent of the screen height, with the body scrolling inside it.

### Where does a panel's main button live?

In a fixed footer below the scroll, so it stays reachable.
