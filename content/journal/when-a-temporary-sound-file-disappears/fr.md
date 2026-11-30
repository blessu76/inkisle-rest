---
title: Quand un fichier audio temporaire disparaît
description: Inkisle vérifie ses fichiers audio temporaires avant la lecture et recrée un fichier manquant au moment où il en a besoin.
slug: when-a-temporary-sound-file-disappears
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, audio de jeu, effets sonores, ambiance marine, fichiers temporaires
image_alt: Une flèche relie le contour pointillé d’un fichier à une icône de fichier en trait plein qui contient une onde.
copy_review: iris 2026-11-29
published: 2026-11-30T17:15+09:00
---

Inkisle lit les effets sonores et l’ambiance marine à partir de fichiers WAV temporaires. Le jeu mémorisait jusqu’ici l’emplacement où il avait écrit un fichier et réutilisait ce chemin. Si le fichier disparaissait pendant la partie, le chemin mémorisé pointait toujours au même endroit, mais la lecture suivante pouvait échouer.

Nous développons Inkisle pour iOS.

## Chercher le fichier avant la lecture

Avant de réutiliser un chemin, le jeu vérifie désormais que le fichier est toujours là. S’il manque, il le réécrit. L’ambiance marine passe par la même vérification au début de chaque nouveau tour de boucle. Si deux demandes du même effet arrivent ensemble après la disparition du fichier, elles partagent une seule réécriture.

## Supprimer un fichier exprès

Dans les tests, nous avons supprimé un fichier d’effet pour vérifier que la demande suivante le recréait et le transmettait à un lecteur de test. Nous avons aussi supprimé le fichier d’ambiance marine entre deux tours et vérifié le suivant. Les tests couvrent la récupération des fichiers et les demandes envoyées au lecteur. Il reste à vérifier sur un téléphone à quelle fréquence cela se produit et ce que l’on entend lors de la reprise.

## Questions fréquentes (FAQ)

### Quand le jeu réécrit-il un fichier audio manquant ?

Il le réécrit quand un effet sonore en a besoin ou au début d’un nouveau tour de l’ambiance marine si le fichier manque.

### Qu’ont vérifié les tests ?

Ils ont vérifié que le fichier était recréé et que la demande suivante parvenait au lecteur de test.
