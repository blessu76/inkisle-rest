---
title: Tinta que se extiende: los pequeños efectos que dicen lo que acaba de pasar
description: En Inkisle, una isla capturada deja una mancha de tinta, una remontada muestra un cartel y la última isla enemiga se ilumina. Para qué sirve cada efecto, cuánto dura y cómo funciona la pista del dedo en la primera partida.
slug: ink-that-spreads
lang: es
translation_of: en
category: making-of
keywords: Inkisle, sensación de juego, respuesta visual, juego móvil, pista de introducción, animación
image_alt: Una mancha de tinta color coral extendiéndose sobre una isla capturada mientras las flotas se mueven entre otras islas.
published: 2026-11-04T19:00+09:00
copy_review: iris 2026-11-15 (translation, mechanical check vs en)
---
En un juego sobre teñir el mapa de tu color, el momento que más importa es **cuando una isla cambia de manos**. Si es solo un cambio de color, es fácil pasarlo por alto en una pantalla pequeña. Por eso añadimos algunos efectos pequeños cuya función es decir «esto acaba de pasar».

## La mancha de captura

Cuando una isla cambia de dueño, una **mancha de tinta** se extiende desde ella con el color del nuevo dueño y se desvanece. Dura unos **0,75 segundos**. La forma es una mancha irregular dibujada del mismo modo que las manchas de la intro, así que el juego y su apertura se ven emparentados. Una prueba comprueba que una captura deja una mancha y que después desaparece.

## Tres momentos que reciben un mensaje

- **Una remontada.** Cuando ibas por detrás y tomas la delantera, aparece un cartel **una sola vez**. Se muestra durante unos 1,6 segundos. «Una vez» es importante: un cartel que salta cada vez que la ventaja cambia de un lado a otro se convierte en ruido.
- **La última isla.** Cuando al enemigo le queda **su última isla**, esa isla se resalta para que sepas adónde apuntar.
- **Terminar un mar.** Despejar un mar entero tiene su propio momento breve, aparte de la hoja de resultados de una sola fase.

## La pista del dedo en la primera partida

Un jugador nuevo no sabe que se arrastra de una isla a otra. La primera vez que entra en una fase, un pequeño **dedo se desliza desde tu isla hasta la otra isla más cercana**. Desaparece en cuanto envías algo, y una prueba lo comprueba. Lo mantuvimos pequeño y breve para no ralentizar a quien ya conoce el control.

## Lo que no hemos comprobado

- Todo esto está cubierto por pruebas de **cuándo** aparece un efecto, no de **cómo se siente**. El momento, el tamaño y el color son primeras suposiciones y nadie ajeno al equipo las ha probado en un teléfono real.
- Todavía no sabemos si el cartel de remontada anima o solo distrae.
