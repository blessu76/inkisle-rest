---
title: When the board meets the left edge
description: Inkisle’s battle board reaches the edge of the screen. We checked where a drag goes when a finger starts there.
slug: when-the-board-meets-the-left-edge
lang: en
category: making-of
keywords: Inkisle, battle board, edge gesture, touch input
image_alt: A coral arrow starts at the left border of a phone outline and points into a dashed selection box on the sea.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

When you start a drag at the left edge of an Inkisle battle, the board needs to receive it. The edge is part of the playing surface on the phone layouts we tested. Start on open water and a drag can draw a box around islands. We’re developing Inkisle for iOS.

We entered battle from the chart in widget tests at two portrait widths, 375 and 320 logical pixels. We started drags at the top, middle and bottom of the board’s left edge. The board received the movement and the battle stayed open after each drag. A separate test at 375 logical pixels checked that a drag from open water drew a selection box.

We also checked that a back request sent to the app by the test still closes the battle. The gesture checks used simulated touches. We still need to check how the edge behaves on an iPhone.

## FAQ

### What happens if a drag starts on open water at the left edge?

In the 375-logical-pixel test, the board drew a selection box and the battle stayed open.

### What screen widths did the tests use?

They used portrait layouts at 375 and 320 logical pixels.
