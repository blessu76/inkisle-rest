---
title: A nickname on the phone, and a board that shows Apple's name
description: Inkisle asks for a nickname once and keeps it on the device and in the player's own iCloud settings. The score board is Game Center, which shows the Apple name, not the nickname. Why we did not build a server for it, and what is still unchecked.
slug: game-center-nickname-board
lang: en
category: making-of
keywords: Inkisle, nickname, Game Center, leaderboard, iCloud, iOS, mobile game
image_alt: A small name tag next to a row of ink islands, with a plain scoreboard drawn beside it.
copy_review: iris 2026-11-15
---
Inkisle asks for a nickname once, and the score board is Apple's **Game Center**. The two are not the same thing, and players sometimes expect them to be. This post explains how each one works.

## The nickname

- It is 2 to 12 characters long. We count characters as a player sees them, so a family emoji counts as one.
- The app asks for it once, after the intro. Players can skip the question, and it is not asked again. They can change it later in Settings.
- It is kept on the device and in the player's own iCloud key-value settings, so the same Apple account can carry it to another phone.
- We do not block particular words and do not check whether two players use the same name. Nothing is sent to a company server, and the nickname is not shown to other players.

## The board

- The board is **Game Center**, and it is available on iOS only. In Settings there is a Game Center row that opens Apple's own screen once the player has signed in.
- There are fifteen boards: a total board, a weekly board that repeats every seven days, and one board for each of the thirteen seas. Scores are whole numbers, and higher is better.
- **The board shows the player's Game Center name, not the Inkisle nickname.** Showing the nickname there would need a server that stores it, and we have not built one.
- If sign-in fails, or the player cancels, nothing happens. There is no error window. Scores are simply not sent.

## What we have not checked

- We have not yet confirmed the whole flow on a real iPhone. That includes sign-in, score upload, and whether the boards show up in App Store Connect the way the code expects.
- The Android side of the score board is not done yet. Android needs the same release, so this is not a finished feature.

## FAQ

### Does the board show the Inkisle nickname?

No. It shows the name the player has in Game Center, which Apple provides. The nickname stays on the device and in the player's iCloud settings.

### Do I need an account to play?

No. Game Center sign-in is only for the board, and it is on iOS only.
