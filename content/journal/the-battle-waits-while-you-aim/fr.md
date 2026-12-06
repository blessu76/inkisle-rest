---
title: Le combat attend pendant que vous visez
description: Quand vous ouvrez le port ou choisissez une cible dans Inkisle, le combat se met en pause. Le cercle de visée peut continuer à bouger.
slug: the-battle-waits-while-you-aim
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, plateau de combat, port, visée, pause
image_alt: Le panneau du port recouvre un plateau marin. Sur l’autre, un cercle de visée corail entoure une île.
copy_review: iris 2026-11-30
published: 2026-12-06T12:07+09:00
---

Vous pouvez ouvrir le port en plein combat dans Inkisle. Tant qu’il reste ouvert, le combat s’arrête. Quand vous refermez le port, le combat reprend. Nous développons Inkisle pour iOS.

En passant du port au choix d’une cible, vous revenez sur le plateau et un cercle de visée apparaît. Il peut pulser pendant que vous décidez où viser. Le combat reste en pause le temps de choisir et reprend si vous annulez.

Dans les tests d’interface, nous avons vérifié que le combat s’arrête quand le port est ouvert, reste en pause pendant l’animation du cercle et reprend quand on ferme le port ou qu’on annule la visée. Les boutons habituels de pause et de reprise ont été testés séparément dans un simulateur iOS. Il reste à vérifier le port et la visée sur un iPhone.

## FAQ

### Le combat avance-t-il pendant que je choisis une cible ?

Le combat reste en pause pendant que le cercle de visée s’anime.

### Que se passe-t-il si j’annule la visée ?

Les commandes de visée se ferment et le combat reprend.
