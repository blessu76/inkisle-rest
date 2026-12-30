---
title: Un bouton passer qui a disparu
description: Sur le ciel clair de jour de l'intro, le bouton passer d'Inkisle est devenu sombre et a disparu derrière les lignes de vitesse. Nous lui avons donné des couleurs fixes clair sur sombre et un test sur cinq moments de la journée.
slug: a-skip-button-that-vanished
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, intro, bouton passer, contraste, interface
image_alt: Un cadre de téléphone avec un ciel de jour clair, des lignes de vitesse qui le traversent et un petit bouton net dans le coin inférieur qui reste lisible par-dessus.
copy_review: iris 2026-12-24
published: 2026-12-30T15:41+09:00
---

L'intro d'Inkisle affiche un bref ciel au lancement, et un bouton passer apparaît dans un coin peu après. Le bouton tirait son texte et son fond de la même palette de ciel que celle utilisée par l'intro — la couleur de titre de la palette pour le libellé et cette même couleur à faible opacité pour le fond. Nous développons Inkisle pour iOS.

Cela marchait sur la plupart des ciels. Mais sur la palette claire de jour, la couleur de titre est sombre, si bien que le bouton est devenu du texte sombre sur une plaque presque transparente. Les lignes de vitesse de l'intro passaient juste à côté, et le libellé s'y est enfoncé. Le bouton était toujours là et toujours tapable; il avait simplement cessé d'être visible.

Le correctif empêche le bouton de suivre la palette du tout. Son libellé est désormais un blanc fixe à 15 points et graisse forte avec une ombre, sa plaque est du noir à 70 pour cent, et il garde une fine bordure blanche. La zone tapable fait au moins 88 sur 48 pixels logiques, il se place tout en haut de la pile, et il reste dans la zone sûre dans le coin inférieur avec une petite marge. Rien de cela ne change selon l'heure.

Un test de widget vérifie maintenant le bouton sur cinq moments de la journée — aube, matin, jour, crépuscule et nuit. Pour chacun, il vérifie que le libellé est clair sur sombre, que la bordure et la taille sont bonnes, que le bouton est la couche supérieure et qu'il reste à l'écran. Nous avons ajouté le test avec le correctif.

## FAQ

### Pourquoi le bouton passer de l'intro a-t-il disparu?

Il utilisait la couleur de titre de la palette de ciel, sombre sur le ciel clair de jour, si bien que le libellé s'est enfoncé dans le fond et les lignes de vitesse derrière.

### Le correctif dépend-il de l'heure?

Non. Le bouton utilise désormais des couleurs fixes clair sur sombre, il est donc identique à toute heure.
