---
title: Une route qui s’arrête devant le nom du large
description: Sur la carte marine d’Inkisle, la route qui quitte une mer montait tout droit à travers le titre même de cette mer. Nous avons fait reculer poliment la ligne de route derrière le nom, et ajouté un test de pixels qui la garde.
slug: a-road-that-stops-at-the-names
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, carte marine, route, ordre de dessin, contraste
image_alt: Une ligne de route en pointillés montant d’une île vers le titre d’une mer et s’arrêtant juste avant les lettres.
copy_review: iris 2026-12-20
published: 2026-12-25T16:11+09:00
---

La carte marine d’Inkisle est une longue route de niveaux regroupés en mers. Chaque mer porte un titre en haut. Une ligne de route part de l’île la plus haute d’une mer et monte tout droit, et sur un téléphone étroit, cette ligne passait droit à travers le nom de la mer. On pouvait encore lire le nom — les lettres étaient dessinées par-dessus —, mais la ligne en pointillés qui apparaissait dans les interstices entre les lettres ressemblait à une erreur, et c’en était une. Inkisle est en développement pour iOS.

## Ce qui n’allait pas, en réalité

Le titre était déjà dessiné au-dessus de la route dans l’ordre des calques, donc ce n’était pas un cas où la route couvrait le texte. Le problème était que le titre n’avait pas de fond : la plupart des en-têtes de mer reposent sur une petite plaque de papier, mais les simples non, si bien que la route apparaissait dans l’espace autour de chaque lettre. La route qui quitte une mer monte depuis l’île la plus haute de cette mer et traverse l’en-tête, ce qui arrive à la largeur d’un téléphone sur certaines mers comme la 22, la 2-3, la 5-4 et la 14-4.

## La correction

Nous mesurons la place du titre avec la même police, la même échelle et les mêmes marges latérales que l’en-tête, en laissant un petit espacement, puis nous effaçons la route à l’intérieur de cette place. Les îles ne sont pas touchées ; seule la route est dessinée dans son propre calque, et chaque endroit mesuré y est évité avec un bord doux et flou, si bien que la ligne s’efface juste avant les lettres au lieu d’être tranchée net. Quand une carte d’histoire est ouverte, l’en-tête est masqué, donc aucun évitement n’est alors nécessaire. Rien d’autre dans l’en-tête — ses couleurs, sa plaque sur les mers de papier, sa place — n’a changé.

## Le test

Un test vérifie désormais cela directement. Pour un ensemble de mers et deux largeurs, il confirme que le titre « terminé » tombe dans la place évitée, et sur les mers où la route passe sous le titre, il dessine deux fois les mêmes pixels, avec et sans la route, et exige zéro pixel différent sous les lettres. Avant la correction, ce compte n’était pas zéro ; après, il l’est. Le changement a été fait sur la ligne principale actuelle, donc la correction repose sur le code le plus récent.

## Ce que nous n’avons pas vérifié

La correction n’a été contrôlée qu’avec des rendus de test, où la police est un bloc, sur deux largeurs et deux langues. Sur un écran large (un iPad en paysage), la route passe à côté du titre ; nous avons confirmé que cette disposition passe toujours son propre test, mais nous ne l’avons pas reprise en capture. À une largeur très étroite (320), un titre anglais qui se replie sur deux lignes peut encore toucher le bord de l’île du haut ; cette disposition précède ce changement et sort du cadre ici. Nous ne l’avons pas regardé sur un vrai téléphone.

## FAQ

### Pourquoi une ligne en pointillés traversait-elle le nom du large sur la carte d’Inkisle ?

La route qui quitte une mer montait depuis son île la plus haute et traversait l’en-tête, et les en-têtes simples n’avaient pas de fond pour la cacher. Désormais la ligne est effacée là où se trouve le titre.

### Les îles ont-elles bougé ?

Non. Seul le dessin de la ligne de route a changé ; les positions des îles, les couleurs et l’en-tête lui-même sont identiques.
