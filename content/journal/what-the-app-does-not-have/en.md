---
title: What the app does not have: no ad SDK, no account needed to play
description: Some of Inkisle's design is about what is left out. The app has no ad SDK, you do not need an account to play, and progress is saved on the phone. What we decided and what we have not checked yet.
slug: what-the-app-does-not-have
lang: en
category: making-of
keywords: Inkisle, no ads, no account, offline, iCloud, mobile game
image_alt: A coral island drawn as a simple ink blot on a cream background, the Inkisle app icon.
published: 2026-11-09T19:00+09:00
copy_review: iris 2026-11-15
---
A lot of what makes an app feel good is what it does **not** do. For the first version of Inkisle we decided on a short list of things to leave out.

## What is left out

- **No ad SDK.** The app does not include an advertising SDK. There are no rewarded ads, no interstitial ads, and no ad-removal purchase.
- **No account needed to play.** You open the app and play. On iOS, Game Center is used for leaderboards and is optional.
- **Progress is saved on the phone.** On the same Apple account, progress can carry over through iCloud.

Inkisle has no ads. It has an optional in-app support purchase that unlocks nothing in the game. Whether it ships in the first release is not decided yet.

## Two platforms, shipped together

Inkisle is for iOS and Android, and **the two are shipped together**. Neither platform goes out on its own.

## What we have not checked

- Build 2 went up on TestFlight on 2026-10-29 (the only distribution recorded in the release notes is this iOS build). We have not formally submitted the app to either store, and we have not confirmed how much it has been used on a **real iPhone or Android phone**. Things like store review, in-app screens in other languages and how the icon looks on different launchers are still open.
- "No tracking" describes what is in our own code and package list. We have not audited the packages we depend on beyond reading their descriptions.

## FAQ

### Does Inkisle need an account?

No. You open the app and play, with no sign-up or sign-in. Progress stays on the phone.

### Does Inkisle have ads or tracking?

No advertising, analytics or sign-in package is in the app's package list. We have not audited the packages we depend on beyond reading their descriptions.

### Which platforms is it built for?

Flutter builds iOS and Android from one codebase, portrait only, with iOS 13 and Android API 24 as minimums. The plan is to start with one platform first, and it is not released.

