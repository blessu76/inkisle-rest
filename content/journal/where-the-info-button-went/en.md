---
title: Where the info button went
description: Inkisle's main screen had a small info button and a release notes link. Both left, and everything they showed — licenses, the operator, a contact address, an age note — moved into a settings sheet that never rises past 60 percent of the screen.
slug: where-the-info-button-went
lang: en
category: making-of
keywords: Inkisle, settings, information panel, interface, about
image_alt: A phone screen whose lower half is a settings sheet listing rows, with a small close button in the corner.
copy_review: iris 2026-12-20
published: 2026-12-26T12:44+09:00
---

The main screen of Inkisle used to carry two small doors into information: an info button beside the star counter in the header, and a release notes link under the logo. Both are gone, and the information moved to where settings already lives. We’re developing Inkisle for iOS.

## Why they left

Each of them opened a panel of its own, and neither panel was used often. A screen that shows your progress and one button to play does not need to also hold a licenses page one tap away. Removing both keeps the main screen to what it is for: your place on the chart and the next stage. The release notes still exist — they open from a row inside settings now, as an in-app sheet, with no separate page behind a link.

## What the settings sheet carries now

Moving the panel let us tidy what it held. The settings sheet already had the privacy policy, the terms and the version. It gained the items that used to sit in the info panel: an open-source licenses page, the operator's name, a contact address you can tap to copy, and a note that the game is made for players aged 16 and over. The privacy policy, the terms and the licenses open the pages they always did; the contact address copies to the clipboard so you can paste it into a mail app.

## One shape for the sheet

The settings sheet now follows the same rule as the other panels added to Inkisle: it never grows past 60 percent of the screen height, it keeps a title row and a close button at the top, and its body scrolls inside. The language picker is unchanged. Because the sheet is capped, the lowest rows need a short scroll to reach — that is intended, not a cut-off.

## What we have not checked

This was checked with test renders at two widths and several languages, not on a real phone. The deleted wording and the one deleted file were confirmed to have no other use in the app. On a very small screen some of the longer translated rows wrap to two lines; the tests check that nothing overflows the sheet at those widths, but we have not looked at the sheet on a device.

## FAQ

### Where did Inkisle's info button go?

It was removed from the main screen. The items it showed — licenses, the operator, a contact address and an age note — now live in the settings sheet.

### Can I still read the release notes?

Yes. They open from a row inside settings as an in-app sheet, without a separate page.
