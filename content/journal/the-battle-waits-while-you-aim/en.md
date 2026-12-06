---
title: The battle waits while you aim
description: When you open the harbor or choose a target in Inkisle, the battle pauses. The aiming ring can still move.
slug: the-battle-waits-while-you-aim
lang: en
category: making-of
keywords: Inkisle, battle board, harbor, targeting, pause
image_alt: A harbor panel covers one sea board, and a coral aiming ring surrounds an island on the other.
copy_review: iris 2026-11-30
published: 2026-12-06T12:07+09:00
---

You can open the harbor in the middle of an Inkisle battle. While it’s open, the battle stops advancing. Close the harbor and the battle continues. We’re developing Inkisle for iOS.

Choosing a target from the harbor puts you back on the board with an aiming ring. The ring can pulse while you decide where to aim. The battle waits while you choose and resumes if you cancel.

In widget tests, we checked that the battle stops while the harbor is open, that it still waits while the aiming ring animates, and that it resumes after closing the harbor or canceling the aim. A separate iOS simulator run checked the regular pause and resume controls. The harbor and aiming checks still need a pass on an iPhone.

## FAQ

### Does the battle advance while I’m choosing a target?

The battle stays paused while the aiming ring animates.

### What happens if I cancel aiming?

The aiming controls close and the battle resumes.
