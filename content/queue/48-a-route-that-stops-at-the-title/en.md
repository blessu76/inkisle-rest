---
title: A route that stops at the title
description: On the sea chart, a route line ran through the sea's title. We cut it short so the line breaks just before the words.
slug: a-route-that-stops-at-the-title
lang: en
category: making-of
keywords: Inkisle, sea chart, drawing, interface
image_alt: A dotted route line that lifts from an island and stops just short of a heading, then reappears above it.
copy_review: quill 2026-12-08
---

On the Inkisle chart, each sea has a heading at the top, and a dotted route line leads out of the sea toward the next one. On some seas the route ran straight up through the heading, so the dots crossed the words. We had drawn the heading above the line, but the heading had no background, so the line still showed between the letters. We’re developing Inkisle for iOS.

The fix measures the heading with the same text style, text scale and width the chart uses, then draws the route into a separate layer and clears exactly that shape out of it with a soft edge. The islands are untouched, and the route now breaks just before the title and continues above it. When a sea's story card is open and the heading is hidden, the cut is not drawn either.

A test renders each sea at phone widths of 320, 375 and 440 logical pixels in Korean and English. Where a route passes under a title, it draws the same spot twice — once with the route hidden and once with it shown — and the pixels under the title have to match. The test failed on the old code and passes now, and eight related chart tests still pass.

## FAQ

### Why did the route cross the title?

The heading was drawn above the line but had no background, so the dots showed between the letters.

### How is it fixed now?

The route is drawn into its own layer and the heading's shape is cleared out of it with a soft edge.
