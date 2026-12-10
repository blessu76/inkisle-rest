---
title: Sound that follows the silent switch
description: An in-house request prompted us to check that Inkisle's sound and rumble settings work. We traced the path end to end and found no bug. On iPhone the sound follows the ring/silent switch by design, and the rumble has no setting of its own.
slug: sound-follows-the-silent-switch
lang: en
category: making-of
keywords: Inkisle, sound, haptics, silent switch
image_alt: A phone with its ring/silent switch flipped to silent, a small crossed-out speaker beside it and a soft vibration mark.
copy_review: quill 2026-12-11
---

An in-house request asked us to check whether Inkisle's sound and rumble settings actually reach the speakers and the motor — a note that turning settings on still seemed to produce nothing in some games. Before changing anything, we followed the whole path in Inkisle — from the settings toggle, through the saved value, to where a sound is played and where the rumble fires — and the path was intact end to end. We found no bug to fix in the code. We’re developing Inkisle for iOS.

On iPhone the sound uses the ambient audio category, which follows the ring/silent switch on purpose: with the phone set to silent, the effects stay quiet. That is the most likely answer to “I turned the sound on and heard nothing,” and it is a product choice rather than a defect. The rumble is a single medium tap when an island is captured, always on, with no setting of its own — so there is no rumble setting in Inkisle that could fail.

One gap we did close: the line that fires the capture rumble had no test, so a future edit could quietly break the connection. It now has one. Two questions were settled rather than left open. The sound keeps following the silent switch — which is why the settings screen already says so — and a rumble toggle is parked on the pre-release backlog, to be paired with that wording if it is ever added.

## FAQ

### Why is there no sound with the phone on silent?

The effects use the ambient audio category, which follows the ring/silent switch by design.

### Is there a setting for the rumble?

No. It is one medium tap on capture, always on, with no setting of its own.
