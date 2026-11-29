---
title: Making room for sea names
description: On narrow charts, a dotted route showed through some sea names. We made the route layer leave a gap that follows the size of the title.
slug: making-room-for-sea-names
lang: en
category: making-of
keywords: Inkisle, sea chart, map design, sea names, rendering
image_alt: Two island markers joined by a dotted route that pauses around the drawn lines of a sea title.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

In the Inkisle sea chart, a route links the stages. On narrower layouts, the path out of a sea sometimes runs right behind its name. The words were already drawn above the route, but the dots still showed through the spaces between the letters.

We’re developing Inkisle for iOS.

## A gap that follows the words

The chart measures the title using the same text style, scale and available width it uses to draw the words. It clears that space in the route layer with a soft edge. The islands and water stay visible through the gap, and the route picks up on the other side.

## Looking for stray pixels

In a widget test, we drew the same patch of the chart with a solid route and then a dotted one. We compared the pixels beneath the title where the route would pass. The test covers Korean and English at widths of 320, 375 and 440 pixels. It checks the drawing in the test layout. Reading the chart on a phone in hand is a separate check.

## FAQ

### What changes on the sea chart?

The route leaves a gap around the sea title. You can still see the islands and water there.

### Which widths did the widget test check?

It checked 320, 375 and 440 pixels in Korean and English.
