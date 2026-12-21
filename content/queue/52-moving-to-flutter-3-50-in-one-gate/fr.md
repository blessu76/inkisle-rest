---
title: Passer à un nouveau Flutter en un seul portail
description: Inkisle tourne sur un kit d'appli partagé. Quand la chaîne d'outils est passée à Flutter 3.50.1, nous n'avons pas mis à jour en espérant que ça tienne. Nous avons posé un seul critère d'acceptation et fait monter la mise à jour du kit avec lui.
slug: moving-to-flutter-3-50-in-one-gate
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, Flutter, kit d'appli, mise à niveau, tests
image_alt: Deux feuilles de papier empilées, celle du bas étiquetée d'une ancienne version, et une seule ligne de portail épaisse qui traverse les deux.
copy_review: quill 2026-12-11
---

Inkisle n'est pas une base de code isolée. Le jeu repose sur un kit d'appli partagé par plusieurs applications, et le kit repose lui-même sur Flutter. Quand une chaîne d'outils bouge, tout ce qui est au-dessus bouge avec elle, et la partie risquée n'est jamais le numéro de version : c'est ce qui change en silence en dessous. Nous développons Inkisle pour iOS et Android.

Nous avons donc lié les deux mouvements au lieu de les faire un par un. La montée vers Flutter 3.50.1 et une modification du kit ont été soumises à un seul jeu de critères d'acceptation : le portail vert passe, la feuille du pseudo est correcte en clair comme en sombre, une compilation écrase la sauvegarde d'une plus ancienne sans perdre la progression, et le paquet de publication Android passe un contrôle de ses fichiers point. Une liste, vérifiée une fois, avant que l'un ou l'autre mouvement compte comme terminé.

Nous sommes partis de deux états connus plutôt que d'une supposition. Une branche était la paire plus ancienne — compilation 24 sur le kit 0.5.0. L'autre était la compilation déjà passée par une manche TestFlight sur un kit plus récent, celui qui porte iCloud et Game Center. Choisir entre elles est la vraie décision ; les numéros de version ne font que la décrire.

## Ce que le portail attrape vraiment

Lors d'une première passe, nous avons validé le candidat en lançant l'analyse Dart et en compilant pour un simulateur d'iPhone de 375 points, où nous avons enregistré un pseudo et un bilan en tête-à-tête puis les avons relus. C'est exactement le genre de vérification qu'une montée de version casse en silence : pas la compilation, mais les petites choses mémorisées. L'intérêt d'un portail unique, c'est que la panne se trouve en un seul endroit, à un seul moment, au lieu d'apparaître des jours plus tard comme une sauvegarde qui ne se charge pas.

Nous écrivons ceci pendant que la vérification tourne encore, alors nous le disons franchement : les critères sont fixés, les premières passes sont au vert, et les deux dernières — le cas de l'écrasement de sauvegarde et le contrôle du paquet Android — restent à confirmer avant de le déclarer terminé. Nous préférons publier le portail tel qu'il est plutôt qu'annoncer une version que nous n'avons pas fini de prouver.

## FAQ

### Pourquoi monter Flutter et le kit ensemble ?

Parce que le risque est dans ce qui change en dessous, pas dans le numéro de version. Un seul portail d'acceptation couvre les deux mouvements à la fois.

### Que vérifie le portail ?

Le portail vert, la feuille du pseudo en clair et en sombre, qu'une ancienne sauvegarde survive à une nouvelle compilation, et le contrôle des fichiers point du paquet Android.
