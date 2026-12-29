---
title: La ligne d’alliés qui a planté sur la dernière mer
description: L’acte 30 d’Inkisle ajoute les alliances. Quand les nouveaux actes ont rejoint la ligne principale, une petite ligne qui liste vos alliés a cherché le camp du joueur de la mauvaise façon et a planté dès la première image. Voici la correction d’une ligne, et pourquoi elle a survécu à une barrière de tests au vert.
slug: the-ally-row-that-threw
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, alliance, bug, moteur, tests
image_alt: Deux formes d’île amies reliées par une courte ligne pleine, avec un petit repère au-dessus.
copy_review: iris 2026-12-20
published: 2026-12-27T16:17+09:00
---

L’acte 30 est celui où Inkisle introduit les alliances : quand deux camps sont amis, leurs îles comptent comme un seul camp, et un niveau peut se gagner en tenant la moitié du plateau. Amener les nouveaux actes sur la ligne principale a voulu dire faire passer les alliances par les parties du jeu qui existaient déjà, et l’une de ces parties a cassé. Inkisle est en développement pour iOS.

## Ce qui a cassé

L’écran de bataille garde une petite ligne qui montre quels camps sont amis. Pour remplir la ligne d’un siège, elle cherche l’équipe de ce siège. Les sièges sont numérotés à partir de un, et le siège un est le joueur. La recherche de tout autre siège parcourt la liste des joueurs ordinateur, mais le siège un n’a pas de joueur ordinateur derrière lui, donc demander de la façon habituelle l’équipe du siège un ne trouvait rien et levait une erreur dès la première image où un plateau était dessiné. Les niveaux de l’acte avaient été construits sur leur propre branche, où ils ont été vérifiés, mais la jonction avec l’écran partagé a exposé la faille.

## La correction

Une ligne. Désormais, avant de chercher parmi les joueurs ordinateur, le code vérifie si le siège est celui du joueur : si oui, il renvoie directement l’équipe du joueur, et ce n’est que sinon qu’il cherche parmi les joueurs ordinateur. La carte marine et les règles à deux joueurs ne sont pas touchées, et les anciens actes gardent leur comportement.

## Pourquoi une barrière au vert ne l’a pas attrapé

C’est la partie honnête. L’équipe avait une barrière de tests au vert qui passait sur la branche de l’acte lui-même puis de nouveau sur la ligne fusionnée, et l’erreur est quand même arrivée à l’écran partagé. Les tests de la barrière pour les nouveaux actes pilotaient le moteur du jeu directement, par les règles et les bots, mais pas par le dessin de l’écran où vit la ligne, donc la ligne qui plantait n’a jamais été exécutée par un test. Nous n’avons pas non plus ajouté de test d’écran pour elle dans ce changement ; la correction est venue de la lecture du code pendant la fusion. C’est une limite réelle de ce que la barrière protège : elle couvre bien les règles et l’équilibre, et moins les écrans.

## Ce que nous n’avons pas vérifié

La correction a été vérifiée parce que la ligne fusionnée compile et que ses tests de règles passent, pas en ouvrant l’acte 30 sur un téléphone. Nous n’avons pas non plus ajouté de test qui aurait attrapé le plantage d’origine, donc la même classe d’erreur pourrait repasser par un chemin d’écran. Nous le notons ici plutôt que d’affirmer que la barrière le couvre désormais.

## FAQ

### Qu’est-ce qui a causé le plantage de l’acte 30 d’Inkisle ?

Une ligne de l’écran de bataille cherchait l’équipe du joueur de la même façon qu’elle cherchait celle d’un joueur ordinateur, et le joueur n’a pas de joueur ordinateur derrière lui, donc elle a planté dès la première image.

### Un test l’a-t-il attrapé ?

Non. Les règles de l’acte étaient testées, mais la ligne de l’écran où vivait le plantage n’était pas pilotée par un test, donc une barrière au vert l’a laissé passer sur la ligne fusionnée.
