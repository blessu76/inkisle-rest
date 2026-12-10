---
title: Un son qui suit le bouton silencieux
description: Nous avons suivi de bout en bout le chemin du son et de la vibration d'Inkisle sans trouver de bug. Sur iPhone, le son suit le bouton silencieux à dessein, et la vibration n'a pas de réglage propre.
slug: sound-follows-the-silent-switch
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, son, retour haptique, bouton silencieux
image_alt: Un téléphone avec le bouton silencieux activé, un petit haut-parleur barré à côté et une marque douce de vibration.
copy_review: quill 2026-12-08
---

Un joueur nous a dit que le son et la vibration manquaient alors que les deux étaient activés. Avant de changer quoi que ce soit, nous avons suivi tout le chemin dans Inkisle — du bouton des réglages, en passant par la valeur enregistrée, jusqu'à l'endroit où un son est joué et où la vibration se déclenche — et le chemin était intact de bout en bout. Nous n'avons trouvé aucun bug à corriger dans le code. Nous développons Inkisle pour iOS.

Sur iPhone, le son utilise la catégorie audio ambient, qui suit le bouton silencieux à dessein: avec le téléphone en silencieux, les effets restent muets. C'est la réponse la plus probable à « j'ai activé le son et je n'ai rien entendu », et c'est un choix de produit, pas un défaut. La vibration est une seule tape moyenne à la capture d'une île, toujours active, sans réglage propre.

Nous avons tout de même comblé une lacune: la ligne qui déclenche la vibration de capture n'avait pas de test, donc une modification future pouvait rompre la connexion sans bruit. Elle en a un maintenant. Si la vibration mérite son propre interrupteur, et si le son devrait ignorer le bouton silencieux, sont des décisions que nous laissons ouvertes — les deux changeraient le texte de l'écran des réglages, donc elles vont ensemble.

## FAQ

### Pourquoi n'y a-t-il pas de son quand le téléphone est en silencieux?

Les effets utilisent la catégorie audio ambient, qui suit le bouton silencieux à dessein.

### Y a-t-il un réglage pour la vibration?

Non. C'est une seule tape moyenne à la capture, toujours active, sans réglage propre.
