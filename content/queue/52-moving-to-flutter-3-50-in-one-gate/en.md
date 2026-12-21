---
title: Moving to a new Flutter in one gate
description: Inkisle runs on a shared app kit. When the toolchain moved to Flutter 3.50.1, we did not upgrade and hope. We set one acceptance gate and let the app kit bump ride with it.
slug: moving-to-flutter-3-50-in-one-gate
lang: en
category: making-of
keywords: Inkisle, Flutter, app kit, upgrade, tests
image_alt: Two stacked paper sheets, a lower one labelled with an old version and an upper one, with a single thick gate line across both.
copy_review: quill 2026-12-11
---

Inkisle is not one codebase standing alone. The game sits on a shared app kit that several apps use, and the kit sits on Flutter itself. When a toolchain moves, everything above it moves too, and the risky part is never the version number — it is what quietly changes underneath. We’re developing Inkisle for iOS and Android.

So we tied the two moves together instead of taking them one at a time. A Flutter 3.50.1 upgrade and an app-kit change were held to a single set of acceptance criteria: the green gate passes, the nickname sheet looks right in both light and dark, a build overwrites an older build’s save without losing progress, and the Android release bundle passes a check on its dot files. One list, checked once, before either move counted as done.

We began from two known states rather than a guess. One branch was the older pair — build 24 on app-kit version 0.5.0. The other was the build that had already passed a TestFlight round on a newer app kit, the one that carries iCloud and Game Center. Choosing between them is the real decision; the version numbers only describe it.

## What the gate actually catches

On a first pass we validated the candidate by running the Dart analysis and by building for a 375-point iPhone simulator, where we saved a nickname and a head-to-head record and read them back. That is the kind of check a version bump tends to break in silence — not the compile, but the small remembered things. The point of a single gate is that the failure is found in one place, at one moment, instead of surfacing days later as a save that will not load.

We are writing this while the check is still running, so we are being plain about it: the criteria are set, the first passes are green, and the last two — the overwrite-save case and the Android bundle check — are the ones left to confirm before we call it done. We would rather publish the gate as it is than announce a version we have not finished proving.

## FAQ

### Why upgrade Flutter and the app kit together?

Because the risk is in what changes underneath, not the version number. One acceptance gate covers both moves at once.

### What does the gate check?

The green gate, the nickname sheet in light and dark, that an old save survives a new build, and the dot-file check on the Android bundle.
