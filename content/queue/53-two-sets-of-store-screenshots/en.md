---
title: Two sets of store screenshots, not one
description: Our store screenshot pass caught a mixed-language frame. Inkisle's shots are now captured twice, once in Korean and once in English, so no single image shows two languages at once.
slug: two-sets-of-store-screenshots
lang: en
category: making-of
keywords: Inkisle, store screenshots, languages, App Store
image_alt: Two fanned-out sets of tall phone screenshots, one labelled in Korean and one in English, with a small crossed-out tag between them.
copy_review: quill 2026-12-11
---

Every store listing needs screenshots, and a screenshot is a promise about what the game looks like. On an earlier pass we took six tall iPad frames from a real Inkisle build. They were fine on their own, except that one of them quietly showed two languages at once: a red sea header in Korean sat above an English link to the release notes, because the app drew the header in the device language while that link was still hard-coded in English. Two languages in one still frame is exactly the kind of thing a careful reader notices.

The frames come from the iOS build, which is the one we can run on a simulator today. So for the season-one re-shoot we split the set in two. There is now a Korean set and an English set, six frames each, and each frame is captured with a single language on screen. That means running the same six scenes twice under a different device language, not editing text into a picture. The frames are real build captures at the store's size, portrait, with no alpha channel and no caption burned in — captions are added later, by the store, in each market's language.

## Why the chart frame took the longest

Four of the six scenes went quickly; the map frame did not. It has to show the sea chart without a lock icon, because a lock would advertise content the player cannot open, and it has to show a route line that does not cut across the sea header and smear the text. We tried four spots on the chart and kept one, the 22-4 area, the only one where the route line clears the header and where two different route styles — a dotted loop and a solid blue line — appear together in a single frame. That also happens to match the way the story reads: thirty seas, already well past the early ones.

The bigger fix was the stray English link. It used to sit on the chart screen; now the only control there is the settings button, and the chart header simply follows the device language like everything else. One frame, one language, no exceptions — the same rule the site itself follows across its twelve languages.

## FAQ

### Why capture the screenshots twice?

So that no single still frame shows two languages at once. One Korean set and one English set, six frames each.

### What was wrong with the map screenshot?

An old version mixed a Korean header with an English link. The fix removes the link and keeps the header in the device language.

### Are the screenshots edited or posed?

No. They are real captures from a build, at the store's size, with no text added into the image.
