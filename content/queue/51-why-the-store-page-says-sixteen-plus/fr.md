---
title: Pourquoi la fiche du store indique « 16 ans et plus »
description: Nous avons fixé l'avis d'âge d'Inkisle à 16 ans et plus, puis noté, d'après le code, ce que l'appli collecte et ne collecte pas. Pas de serveur maison, pas d'analyse, pas de SDK publicitaire ; le seul champ de texte libre est le pseudo.
slug: why-the-store-page-says-sixteen-plus
lang: fr
translation_of: en
category: making-of
keywords: Inkisle, classement par âge, vie privée, collecte de données
image_alt: Une feuille de papier portant une grande marque 16+, et à côté trois petits plateaux vides étiquetés compte, analyse et publicité.
copy_review: quill 2026-12-11
---

Inkisle est un jeu calme sur des îles et de l'encre, mais le calme ne décide pas d'un avis d'âge. La fiche d'un store doit répondre à qui s'adresse le jeu, et cette réponse doit tenir à la fois face aux règles de confidentialité des enfants de plusieurs pays. Nous avons fixé l'avis à 16 ans et plus et retiré tout ce qui pointait dans l'autre sens. Nous développons Inkisle pour iOS. Aucune fiche n'est encore publiée sur le store.

Côté code, il y avait peu à retirer. Les douze langues de l'appli n'ont jamais employé les mots enfants, jeunesse ou famille, donc aucune écran n'a eu à être réécrit : nous avons seulement ajouté une ligne qui indique l'âge, dans chaque langue. Le texte du store faisait l'inverse : il contenait une ligne orientée vers une catégorie jeunesse, et nous l'avons changée pour dire clairement que le jeu n'est pas destiné aux enfants et ne choisit pas de catégorie jeunesse.

## Ce que l'appli collecte et ne collecte pas

Nous avons noté les réponses d'après le code et non de mémoire, car le formulaire du store les demande par oui ou non. Rien n'atteint un serveur que nous exploitons. L'appli n'a ni compte, ni connexion, ni SDK d'analyse, ni SDK publicitaire, ni SDK de plantage. Les identifiants qu'un traqueur rechercherait — l'identifiant publicitaire et les divers identifiants d'appareil — ne sont même pas lus.

Ce qui existe est mince. Le pseudo que vous saisissez pour le classement est un texte libre de deux à douze caractères, enregistré sur l'appareil et, si iCloud est actif, dans votre propre espace iCloud privé, pas chez nous. Sur iOS, le classement n'envoie que le score à Game Center ; le pseudo ne part jamais avec lui. Les paiements, le jour venu, sont traités par le store lui-même.

## L'étiquette qui suit

Apple et Google posent tous deux un questionnaire « quelles données collectez-vous », et notre réponse honnête est : presque aucune. L'écrire est tout l'intérêt : une courte liste que nous pouvons défendre vaut mieux qu'un paragraphe que nous ne pouvons pas. Deux endroits pourront encore demander une étape d'âge plus tard : le pseudo en texte libre et les commentaires, si le site venait à les activer. Nous les avons notés et ne les avons pas construits. Nous avons aussi laissé une question ouverte au dossier : la façon dont la synchronisation iCloud du pseudo et le score Game Center doivent être déclarés dans les étiquettes de confidentialité n'est pas tout à fait tranchée, et il faut la vérifier face aux consoles des stores avant tout envoi.

## FAQ

### Inkisle collecte-t-il mes données ?

Aucune donnée ne part vers un serveur que nous exploitons. Pas de compte, d'analyse ni de SDK publicitaire ; le pseudo reste sur votre appareil ou dans votre propre iCloud.

### Pourquoi 16 ans et plus ?

Nous avons fixé un seul âge plancher pour tout le studio et l'avons inscrit dans l'appli et le texte du store, donc aucun écran ne laisse penser que le jeu est pour les enfants.
