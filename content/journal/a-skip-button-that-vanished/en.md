---
title: A skip button that vanished
description: On the intro's bright day sky, Inkisle's skip button turned dark and disappeared behind the speed lines. We gave it fixed light-on-dark colors and a test across five times of day.
slug: a-skip-button-that-vanished
lang: en
category: making-of
keywords: Inkisle, intro, skip button, contrast, interface
image_alt: A phone frame with a bright daytime sky, speed lines crossing it and a small crisp button in the lower corner that stays readable over them.
copy_review: iris 2026-12-24
published: 2026-12-30T15:41+09:00
---

The Inkisle intro plays a short sky at launch, and a skip button appears in a corner a moment in. The button drew its text and its background from the same sky palette the intro was using — the palette's title color for the label, and the same color at a low opacity for the background. We’re developing Inkisle for iOS.

That worked on most skies. On the bright day palette, though, the title color is dark, so the button became dark text on a nearly transparent plate. The intro's speed lines ran right past it, and the label sank into them. The button was still there and still tappable; it had simply stopped being visible.

The fix stops the button from following the palette at all. Its label is now fixed white at 15 points and heavy weight with a shadow, its plate is black at 70 percent, and it keeps a thin white border. The tap target is at least 88 by 48 logical pixels, it sits at the very top of the stack, and it stays inside the safe area in the lower corner with a small margin. None of that changes with the time of day.

A widget test now checks the button across five times of day — dawn, morning, day, dusk and night. For each it asserts the label is light on dark, the border and size are right, the button is the topmost layer and it stays on screen. We added the test along with the fix.

## FAQ

### Why did the intro's skip button disappear?

It used the sky palette's title color, which is dark on the bright day sky, so the label sank into the background and the speed lines behind it.

### Does the fix depend on the time of day?

No. The button now uses fixed light-on-dark colors, so it looks the same at every time of day.
