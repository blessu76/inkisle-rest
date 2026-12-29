---
title: La carte à une largeur qu’aucun téléphone n’a
description: Inkisle n’a pas de version web ni de mode paysage, donc pour vérifier le comportement de sa carte sur un écran très large, nous l’avons dessinée dans un test à 1 280 pixels et lu les chiffres. Aucun code n’a changé ; un test a été ajouté.
slug: the-chart-at-a-width-no-phone-has
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, carte marine, mise en page, tests, écrans larges
image_alt: Une carte large avec une seule rangée de formes d’île étalée, et une ligne de marge en pointillés de chaque côté.
copy_review: iris 2026-12-20
published: 2026-12-28T13:20+09:00
---

La carte marine d’Inkisle est conçue pour un téléphone tenu à la verticale d’une main, et c’est la seule forme sous laquelle l’app sort : pas de version web, pas de mode paysage. Alors quand une question s’est posée sur l’allure de la carte sur un écran très large, les outils habituels n’étaient pas disponibles — il n’y avait aucune fenêtre où l’ouvrir. Nous y avons répondu en dessinant la carte dans un test à une largeur de 1 280 pixels et en lisant les chiffres. Inkisle est en développement pour iOS.

## Pourquoi un test

Un test peut disposer un écran à n’importe quelle taille, même une qu’aucun appareil pris en charge ne possède. Nous avons réglé la carte à 1 280 par 900 pixels logiques, chargé une sauvegarde avec les quatorze mers terminées et utilisé une police arrondie en gras pour les libellés. Cette largeur est plus large que n’importe quel téléphone et qu’une tablette tenue de la façon habituelle, elle sollicite donc la mise en page plus durement qu’un appareil réel. Le même test exécute aussi la carte à 768 pixels, afin que les deux soient vérifiés côte à côte.

## Ce que nous avons vu

Deux choses, toutes deux sur le cas large.

- **Les nœuds restent à l’intérieur.** La carte dispose ses étapes en rangées avec un écart vertical fixe, donc les étaler latéralement ne les fait ni se chevaucher ni se couper. Une vérification numérique confirme que le centre de chaque nœud, plus sa zone de toucher, reste à l’intérieur des bords gauche et droit à 1 280 comme à 768.
- **Les nœuds s’étalent, ils ne se percutent pas.** Comme l’écart entre rangées ne change pas, un écran large donne simplement plus de place sur les côtés à la même disposition. Rien dans la capture large ne se chevauchait ni n’était coupé.

## Ce que nous avons ajouté

Un petit fichier de test avec trois vérifications — les deux vérifications numériques de bornes ci-dessus et un rendu de la carte entière à 1 280, qui assure que chaque nœud est dessiné dans une couleur non blanche et que rien n’a planté. Il n’y a pas de comparaison visuelle à une image enregistrée, car un seul jeu de nombres suffit pour une disposition sans illustration fixe. Aucun code du jeu n’a changé pour cela, donc le changement n’est qu’un test.

## Ce que nous n’avons pas vérifié

La police du test est un bloc, donc les libellés coréens et autres non latins apparaissent comme des formes pleines dans la capture ; les chiffres et les lettres latines sont la vraie police. Le rendu est un test, pas une vraie fenêtre, et nous n’avons pas ouvert la carte sur une vraie tablette ou un vrai téléphone à cette largeur. Et ces vérifications ne sont pas ajoutées à la barrière quotidienne — dans l’environnement de test, les cas les plus lourds ne tournent que sur demande, donc une régression sur une disposition très large pourrait encore se glisser si personne ne les lance.

## FAQ

### La carte d’Inkisle fonctionne-t-elle sur un écran large ?

Dans un test, sa disposition s’étale sur les côtés et reste dans les bords sur un écran très large, mais Inkisle sort pour des téléphones à la verticale, sans mode paysage ni version web.

### Cela a-t-il changé du code du jeu ?

Non. Cela a ajouté un test qui dessine la carte à 1 280 et 768 pixels ; le jeu lui-même n’a pas été touché.
