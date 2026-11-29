---
title: Faire de la place aux noms des mers
description: Sur les cartes étroites, l’itinéraire en pointillés transparaissait dans certains noms de mers. Il s’interrompt désormais sur une zone qui suit la taille du titre.
slug: making-room-for-sea-names
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, carte marine, conception de cartes, noms des mers, rendu
image_alt: Deux repères d’îles reliés par un itinéraire en pointillés, interrompu autour des lignes qui figurent le titre d’une mer.
copy_review: iris 2026-11-29
published: 2026-11-29T13:30+09:00
---

Sur la carte marine d’Inkisle, un itinéraire relie les niveaux. Sur les écrans étroits, le tracé qui quitte une mer passe parfois juste derrière son nom. Les mots étaient déjà dessinés par-dessus le tracé, mais les points restaient visibles entre les lettres.

Nous développons Inkisle pour iOS.

## Un espace à la taille du titre

La carte mesure le titre avec le même style de texte, le même facteur d’échelle et la même largeur disponible qu’au moment de le dessiner. Elle libère cet espace dans la couche du tracé, avec un bord adouci. Les îles et l’eau y restent visibles, et l’itinéraire reprend de l’autre côté du titre.

## Repérer les pixels qui dépassent

Dans un test de widgets, nous avons dessiné la même portion de carte avec un trait continu, puis avec des pointillés. Nous avons comparé les pixels sous le titre, là où passerait l’itinéraire. Le test couvre le coréen et l’anglais à des largeurs de 320, 375 et 440 pixels. Il vérifie le rendu dans la configuration de test. La lecture de la carte sur un téléphone tenu en main reste à vérifier séparément.

## Questions fréquentes (FAQ)

### Qu’est-ce qui change sur la carte marine ?

L’itinéraire laisse un espace autour du titre de la mer. Les îles et l’eau restent visibles à cet endroit.

### Quelles largeurs le test de widgets a-t-il vérifiées ?

Il a couvert 320, 375 et 440 pixels en coréen et en anglais.
