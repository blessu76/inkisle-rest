---
title: Why the store page says sixteen and over
description: We settled Inkisle's age notice at 16 and over, then wrote down what the app does and does not collect. There is no developer server, no analytics and no ad SDK — the one free-text field is the nickname.
slug: why-the-store-page-says-sixteen-plus
lang: en
category: making-of
keywords: Inkisle, age rating, privacy, data collection
image_alt: A paper sheet with a large 16+ mark, and beside it three small empty trays labelled account, analytics and ads.
copy_review: quill 2026-12-11
---

Inkisle is a quiet game about islands and ink, but quiet does not settle an age notice. A store listing has to answer who the game is for, and that answer has to hold up against child-privacy rules in several countries at once. We set the notice at sixteen and over and cleared out anything that pointed the other way. We’re developing Inkisle for iOS. No store page is live yet.

On the code side there was little to remove. The twelve app languages never used the words kids, children or family, so no screen had to be rewritten — we only added a line that states the age, in every language. The store copy did the opposite: it had a line leaning toward a children's category, and we changed it to say plainly that the game is not made for children and does not choose a kids category.

## What the app does and does not collect

We wrote the answers down against the code rather than from memory, because a store form asks them as yes-or-no. Nothing reaches a server we run. There is no account, no login, no analytics SDK, no ad SDK and no crash SDK in the app. The identifiers a tracker would want — the advertising id and the various device ids — are never read.

What does exist is small. The nickname you type for the scoreboard is free text of two to twelve characters, and it is saved on the device and, when iCloud is on, to your own private iCloud store — not to us. On iOS the leaderboard sends only the score to Game Center; the nickname never goes with it. Payments, when they come, are handled by the store itself.

## The label that follows

Apple and Google both ask a “what data do you collect” questionnaire, and our honest answer is: almost nothing. Writing that down is the point — a short list we can defend beats a paragraph we cannot. Two places may still need an age step later: a free-text nickname, and comments if the website ever turns them on. We noted them and did not build them. We also left one open question on the record: how the nickname's iCloud sync and the Game Center score should be answered on the privacy labels is not fully settled, and it has to be checked against the store consoles before anything is submitted.

## FAQ

### Does Inkisle collect my data?

No data goes to a server we run. There is no account, analytics or ad SDK; the nickname stays on your device or your own iCloud.

### Why sixteen and over?

We set one age floor for the whole studio and wrote it into the app and store copy, so no screen suggests the game is for children.
