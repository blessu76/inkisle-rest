---
title: Quand le plateau atteint le bord gauche
description: Le plateau de combat d’Inkisle s’étend jusqu’au bord de l’écran. Nous avons vérifié où arrive le geste quand le doigt part de ce bord.
slug: when-the-board-meets-the-left-edge
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, plateau de combat, geste de bord, commandes tactiles
image_alt: Une flèche corail part du bord gauche d’un téléphone dessiné et pointe vers un cadre de sélection en pointillés sur la mer.
copy_review: iris 2026-11-30
published: 2026-12-04T17:35+09:00
---

Quand on fait glisser le doigt depuis le bord gauche d’un combat dans Inkisle, le plateau doit recevoir le mouvement. Dans les mises en page pour téléphone que nous avons testées, le bord fait partie de la zone de jeu. En partant du large, on peut tracer un cadre autour des îles à sélectionner. Nous développons Inkisle pour iOS.

Dans les tests d’interface, nous sommes entrés en combat depuis la carte marine, en mode portrait, sur des largeurs de 375 et 320 pixels logiques. Nous avons commencé le geste en haut, au milieu et en bas du bord gauche du plateau. Le plateau a reçu le mouvement et le combat est resté ouvert après chaque geste. Un autre test, à 375 pixels logiques, a vérifié qu’un geste parti du large dessinait bien un cadre de sélection.

Nous avons aussi vérifié que le combat se ferme lorsque le test envoie une demande de retour à l’application. Les gestes ont été testés avec des touchers simulés. Il reste à vérifier la réaction du bord sur un iPhone.

## FAQ

### Que se passe-t-il si le geste part du large au bord gauche ?

Dans le test à 375 pixels logiques, le plateau a affiché un cadre de sélection et le combat est resté ouvert.

### Quelles largeurs d’écran ont été testées ?

Nous avons utilisé des mises en page en mode portrait de 375 et 320 pixels logiques de large.
