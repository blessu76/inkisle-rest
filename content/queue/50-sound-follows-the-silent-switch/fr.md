---
title: Un son qui suit le bouton silencieux
description: Une demande interne nous a poussés à vérifier que les réglages de son et de vibration d'Inkisle agissent vraiment. Nous avons suivi le chemin de bout en bout sans trouver de bug. Sur iPhone, le son suit le bouton silencieux à dessein, et la vibration n'a pas de réglage propre.
slug: sound-follows-the-silent-switch
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, son, retour haptique, bouton silencieux
image_alt: Un téléphone avec le bouton silencieux activé, un petit haut-parleur barré à côté et une marque douce de vibration.
copy_review: quill 2026-12-11
---

Une demande interne nous a chargés de vérifier que les réglages de son et de vibration d'Inkisle atteignent bien le haut-parleur et le moteur — avec la note que, même activés, ils semblaient ne rien produire dans certains jeux. Avant de changer quoi que ce soit, nous avons suivi tout le chemin dans Inkisle — du bouton des réglages, en passant par la valeur enregistrée, jusqu'à l'endroit où un son est joué et où la vibration se déclenche — et le chemin était intact de bout en bout. Nous n'avons trouvé aucun bug à corriger dans le code. Nous développons Inkisle pour iOS.

Sur iPhone, le son utilise la catégorie audio ambient, qui suit le bouton silencieux à dessein: avec le téléphone en silencieux, les effets restent muets. C'est la réponse la plus probable à « j'ai activé le son et je n'ai rien entendu », et c'est un choix de produit, pas un défaut. La vibration est une seule tape moyenne à la capture d'une île, toujours active, sans réglage propre — il n'y a donc aucun réglage de vibration qui pourrait échouer.

Nous avons tout de même comblé une lacune: la ligne qui déclenche la vibration de capture n'avait pas de test, donc une modification future pouvait rompre la connexion sans bruit. Elle en a un maintenant. Deux questions ont été tranchées plutôt que laissées ouvertes. Le son continue de suivre le bouton silencieux — c'est pourquoi l'écran des réglages le dit déjà — et un interrupteur de vibration est rangé sur la liste d'avant-lancement, à ajouter avec ce texte s'il arrive un jour.

## FAQ

### Pourquoi n'y a-t-il pas de son quand le téléphone est en silencieux?

Les effets utilisent la catégorie audio ambient, qui suit le bouton silencieux à dessein.

### Y a-t-il un réglage pour la vibration?

Non. C'est une seule tape moyenne à la capture, toujours active, sans réglage propre.
