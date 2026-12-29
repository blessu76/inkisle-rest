---
title: The chart at a width no phone has
description: Inkisle has no web build and no landscape mode, so to check how its chart behaves on a very wide screen we rendered it inside a test at 1280 pixels and read the numbers. No code changed; a test was added.
slug: the-chart-at-a-width-no-phone-has
lang: en
category: making-of
keywords: Inkisle, sea chart, layout, testing, wide screens
image_alt: A wide chart with a single row of island shapes spread across it, and a dashed margin line down each side.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

Inkisle's chart is built for a phone held upright with one hand, and that is the only shape the app ships in: there is no web build and no landscape mode. So when a question came up about how the chart would look on a very wide screen, the usual tools were not available — there was no window to open it in. We answered it by drawing the chart inside a test at a width of 1280 pixels and reading the numbers. We’re developing Inkisle for iOS.

## Why a test

A test can lay a screen out at any size, even one no supported device has. We set the chart to 1280 by 900 logical pixels, loaded a save with all fourteen seas cleared, and used a rounded bold font for the labels. That width is wider than any phone and wider than a tablet held the usual way, so it exercises the layout harder than a real device would. The same test runs the chart at 768 pixels too, so both are checked side by side.

## What we saw

Two things, both about the wide case.

- **The nodes stay inside.** The chart lays its stages out in rows with a fixed vertical gap, so spreading them sideways does not make them overlap or clip. A numeric check confirms the centre of every node, plus its tap area, stays within the left and right edges at both 1280 and 768.
- **The nodes spread out, they do not collide.** Because the row spacing does not change, a wide screen just gives the same layout more room at the sides. Nothing in the wide capture overlapped or was cut off.

## What we added

A small test file with three checks — the two numeric boundary checks above and a render of the full chart at 1280, which asserts every node is drawn in some non-white colour and that nothing threw. There is no visual compare to a stored image, because a single number set is enough for a layout that has no fixed artwork. No game code changed for this, so the change is a test only.

## What we have not checked

The test font is a block, so Korean and other non-Latin labels appear as filled shapes in the capture; numbers and Latin letters are the real font. The render is a test, not a real window, and we have not opened the chart on a real tablet or phone in this width. And these checks are not added to the daily gate — in the test setup the heaviest cases only run when asked, so a regression on a very wide layout could still slip in unless someone runs them.

## FAQ

### Does Inkisle's chart work on a wide screen?

Its layout spreads sideways and stays inside the edges on a very wide screen in a test, but Inkisle ships for phones held upright, with no landscape mode and no web build.

### Did this change any game code?

No. It added a test that renders the chart at 1280 and 768 pixels; the game itself was untouched.
