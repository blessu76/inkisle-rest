---
title: Pas encore de nuage sur Android
description: Sur iOS, Inkisle garde la progression dans iCloud. Sur Android, le même code se rabat sur l'appareil seul, et le classement reste masqué tant que le kit partagé n'a pas de voie Android.
slug: no-cloud-on-android-yet
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, Android, iCloud, classement
image_alt: Deux contours de téléphone, l'un relié à un nuage et l'autre seul, à côté d'un cadre de tableau de scores vide.
copy_review: quill 2026-12-11
---

Inkisle enregistre la progression avec un seul morceau de code partagé. Sur iOS, ce code remet au jeu un stockage adossé à iCloud, si bien que la progression, le choix de langue et de pseudo et le solde d'Ink gratuit suivent le même compte Apple vers un autre appareil. Sur Android, le même appel renvoie un stockage qui garde tout sur le téléphone. Nous développons Inkisle pour iOS et Android.

Le classement suit le même schéma. iOS envoie les scores via Game Center. Sur Android, le code demande un récepteur de scores et en reçoit un qui ne fait rien, et l'identifiant d'appli Play Games et les identifiants de tableau sont encore vides, donc l'écran de classement reste masqué au lieu d'afficher un bouton inopérant.

C'est un point d'arrêt volontaire, pas un défaut à corriger dans la seule application. Android pourra réutiliser les mêmes clés de sauvegarde et les mêmes règles de fusion quand le kit partagé aura une voie Android — une option que nous examinons est les Saved Games de Google Play Games, avec le stockage de l'appareil en secours quand personne n'est connecté ou que le téléphone est hors ligne. Ce n'est pas encore tranché, et jusque-là la progression Android reste sur l'appareil.

## FAQ

### Que faudrait-il pour qu'Android porte la progression entre téléphones?

Le kit partagé aurait besoin d'une voie cloud Android qui garde les mêmes clés de sauvegarde et règles de fusion; jusque-là Android garde la progression sur l'appareil uniquement.

### Pourquoi le classement manque-t-il sur Android?

L'identifiant d'appli Play Games et les identifiants de tableau sont vides, donc le code masque l'entrée au lieu d'afficher un bouton mort.
