---
title: Une route qui s'arrête au titre
description: Sur la carte marine, une ligne de route traversait le titre du secteur. Nous l'avons coupée pour qu'elle se rompe juste avant les mots.
slug: a-route-that-stops-at-the-title
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, carte marine, dessin, interface
image_alt: Une ligne de route en pointillés qui part d'une île et s'arrête juste avant un titre, puis réapparaît au-dessus.
copy_review: quill 2026-12-08
---

Sur la carte d'Inkisle, chaque secteur a un titre en haut, et une ligne de route en pointillés sort du secteur vers le suivant. Sur certains secteurs, la route montait droit à travers le titre, si bien que les points croisaient les mots. Nous dessinions le titre au-dessus de la ligne, mais le titre n'avait pas de fond, donc la ligne restait visible entre les lettres. Nous développons Inkisle pour iOS.

La correction mesure le titre avec le même style de texte, la même échelle et la même largeur que la carte, puis dessine la route dans un calque à part et en retire exactement cette forme avec un bord doux. Les îles restent intactes, et la route se rompt maintenant juste avant le titre avant de reprendre au-dessus. Quand la carte d'histoire d'un secteur est ouverte et que le titre est masqué, la découpe n'est pas dessinée non plus.

Un test dessine chaque secteur à des largeurs de téléphone de 320, 375 et 440 pixels logiques, en coréen et en anglais. Là où une route passe sous un titre, il dessine le même endroit deux fois — une fois la route masquée, une fois affichée — et les pixels sous le titre doivent correspondre. Le test échouait sur l'ancien code et passe maintenant, et huit tests de carte liés passent toujours.

## FAQ

### Pourquoi la route traversait-elle le titre?

Le titre était dessiné au-dessus de la ligne mais n'avait pas de fond, donc les points se voyaient entre les lettres.

### Comment est-ce corrigé maintenant?

La route est dessinée dans son propre calque et la forme du titre en est retirée avec un bord doux.
