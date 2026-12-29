---
title: The ally row that threw on the last sea
description: Act 30 of Inkisle adds alliances. When the new acts joined the main line, a small row that lists your allies looked up the player's team the wrong way and threw on the first frame. Here is the one-line fix and why it survived a green test gate.
slug: the-ally-row-that-threw
lang: en
category: making-of
keywords: Inkisle, alliance, bug, engine, testing
image_alt: Two friendly island shapes linked by a short solid line, with a small tooltip caret above them.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

Act 30 is where Inkisle introduces alliances: when two sides are friendly, their islands count as one side, and a stage can be won by holding half the board. Bringing the new acts onto the main line meant wiring alliances through the parts of the game that already existed, and one of those parts broke. We’re developing Inkisle for iOS.

## What broke

The battle screen keeps a small row that shows which sides are friendly. To fill a seat's row it looks up that seat's team. Seats are numbered from one, and seat one is the player. The lookup for every other seat searches the list of computer players, but seat one has no computer player behind it, so asking the plain way for seat one's team found nothing and raised an error on the very first frame a board was drawn. The act's stages had been built on their own branch, where they were checked, but the join with the shared screen exposed the gap.

## The fix

One line. Before searching the computer players, code now checks whether the seat is the player's: if it is, it returns the player's team directly, and only otherwise does it search the computer players. The chart and the two-player rules are untouched, and the old acts keep their behaviour.

## Why a green gate did not catch it

This is the honest part. The team had a green test gate that passed on the act's own branch and again on the merged line, and the error still reached the shared screen. The gate's tests for the new acts drove the game engine directly, through the rules and the bots, but not through the drawing of the screen where the row lives, so the throwing line was never run by a test. We did not add a screen test for it in this change either; the fix came from reading the code during the merge. That is a real limit of what the gate guards: it covers rules and balance well, and screens less so.

## What we have not checked

The fix was verified by the merged line building and its rules tests passing, not by opening act 30 on a phone. We have not added a test that would have caught the original crash, so the same class of mistake could slip past again on a screen path. We are noting that here rather than claiming the gate now covers it.

## FAQ

### What caused the crash on Inkisle's act 30?

A row on the battle screen looked up the player's team the same way it looked up a computer player's, and the player has no computer player behind it, so it threw on the first frame.

### Was it caught by a test?

No. The act's rules were tested, but the screen row where the crash lived was not driven by a test, so a green gate still let it through to the merged line.
