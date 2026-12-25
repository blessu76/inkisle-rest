---
title: A road that stops at the sea's name
description: On Inkisle's chart, the road out of a sea ran straight up through the sea's own title. We made the route line step politely behind the name, and added a pixel test that guards it.
slug: a-road-that-stops-at-the-names
lang: en
category: making-of
keywords: Inkisle, sea chart, route, drawing order, contrast
image_alt: A dotted route line from an island rising toward a sea title and stopping just short of the letters.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

Inkisle's chart is one long road of stages grouped into seas. Each sea has a title at its top. A route line leaves the top island of a sea and runs straight up, and on a narrow phone that line passed right through the sea's name. You could still read the name — the letters were drawn on top — but the dotted line showing through the gaps between them looked like a mistake, and it was one. We’re developing Inkisle for iOS.

## What was actually wrong

The title was already drawn above the route in the layering order, so this was not a case of the road covering the text. The problem was that the title had no backing: most sea headers sit on a small paper plate, but the plain ones do not, so the road showed through the space around each letter. The route that leaves a sea rises from that sea's highest island and crosses the header, which happens on a phone's width on particular seas such as 22, 2-3, 5-4 and 14-4.

## The fix

We measure the title's place with the same font, scale and side margins the header uses, leaving a small padding, and then erase the route inside that place. The islands are untouched; only the route is drawn into its own layer, and each measured spot is punched out of that layer with a soft, blurred edge, so the line fades out just before the letters instead of being cut with a hard line. When a story card is open the header is hidden, so no punch is needed then. Nothing else about the header — its colors, its plate on paper seas, its place — changed.

## The test

A test now checks this directly. For a set of seas and two widths, it confirms the "cleared" title sits inside the punched place, and on seas where the route passes under the title it draws the same pixels twice with and without the road and requires zero differing pixels beneath the letters. Before the fix that count was not zero; after it, it is. The change was made on top of the current main line, so the fix sits on the latest code.

## What we have not checked

The fix was checked with test renders, where the font is a blocky placeholder, at two widths and two languages. On a wide screen (an iPad in landscape) the road passes to the side of the title instead, and we confirmed that layout still passes its own test but did not re-shoot it. At a very narrow width (320) an English title that wraps to two lines can still touch the top island's edge; that layout predates this change and is out of scope here. We have not looked at it on a real phone.

## FAQ

### Why did a dotted line cross the sea name on Inkisle's chart?

The route out of a sea rose from its top island and crossed the header, and the plain headers had no backing to hide it. The line is now erased where the title sits.

### Did the islands move?

No. Only the route line's drawing changed; island positions, colors and the header itself are the same.
